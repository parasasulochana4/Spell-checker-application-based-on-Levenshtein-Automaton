from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import re
from algorithms import (
    levenshtein_matrix,
    levenshtein_vector,
    levenshtein_automaton,
    levenshtein_trie
)
import time
from collections import defaultdict
import os

# Load definitions at startup
def load_definitions():
    definitions_path = os.path.join(os.path.dirname(__file__), 'definitions.json')
    try:
        with open(definitions_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

# Global definitions dictionary
DEFINITIONS = load_definitions()

class SpellCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('sentence_checker.html', 'r', encoding='utf-8') as f:
                self.wfile.write(f.read().encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'404 Not Found')

    def do_POST(self):
        if self.path == '/check':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(post_data)
            
            text = data.get('text', '').strip()
            max_distance = min(max(int(data.get('max_distance', 2)), 1), 3)
            
            if not text:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': 'Please enter some text'}).encode())
                return
                
            results = self.check_sentence(text, max_distance)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(results).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'404 Not Found')
    
    def check_sentence(self, text, max_distance):
        # Get the absolute path to dataset.txt
        dataset_path = os.path.join(os.path.dirname(__file__), 'dataset.txt')
        
        # Load dictionary
        with open(dataset_path, 'r', encoding='utf-8') as f:
            dictionary = set(word.strip().lower() for word in f if word.strip())
        
        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        results = {
            'original_text': text,
            'sentences': [],
            'statistics': {
                'total_sentences': len(sentences),
                'total_words': 0,
                'misspelled_words': 0,
                'processing_time': 0
            }
        }
        
        start_time = time.time()
        
        for sentence in sentences:
            # Split into words and non-words
            tokens = re.findall(r'(\w+|\W+)', sentence)
            sentence_data = {
                'original': sentence,
                'tokens': [],
                'misspelled': 0
            }
            
            for token in tokens:
                # Skip non-word tokens
                if not token.strip() or not token[0].isalpha():
                    sentence_data['tokens'].append({
                        'token': token,
                        'is_word': False,
                        'is_correct': None
                    })
                    continue
                
                # It's a word, check spelling
                results['statistics']['total_words'] += 1
                word_lower = token.lower()
                
                if word_lower in dictionary:
                    sentence_data['tokens'].append({
                        'token': token,
                        'is_word': True,
                        'is_correct': True
                    })
                else:
                    # Get suggestions for misspelled word
                    suggestions = self.get_suggestions(word_lower, dictionary, max_distance)
                    
                    sentence_data['tokens'].append({
                        'token': token,
                        'is_word': True,
                        'is_correct': False,
                        'suggestions': suggestions
                    })
                    sentence_data['misspelled'] += 1
                    results['statistics']['misspelled_words'] += 1
            
            results['sentences'].append(sentence_data)
        
        results['statistics']['processing_time'] = time.time() - start_time
        results['statistics']['accuracy'] = (
            (results['statistics']['total_words'] - results['statistics']['misspelled_words']) / 
            results['statistics']['total_words'] * 100
        ) if results['statistics']['total_words'] > 0 else 100
        
        return results
    
    def get_suggestions(self, word, dictionary, max_distance):
        suggestions = []
        word_lower = word.lower()
        
        # First check for exact matches with different cases
        if word_lower in dictionary:
            # Return the word as a suggestion object with definition
            definition = DEFINITIONS.get(word_lower, "No definition available")
            return [{
                'word': word_lower,
                'definition': definition
            }]
        
        # Check for words within edit distance
        for dict_word in dictionary:
            # Skip words that are too different in length
            if abs(len(dict_word) - len(word)) > max_distance:
                continue
                
            distance = levenshtein_vector(word_lower, dict_word)
            if distance <= max_distance:
                suggestions.append((dict_word, distance))
        
        # Sort by distance, then alphabetically
        suggestions.sort(key=lambda x: (x[1], x[0]))
        
        # Get top 5 unique suggestions with definitions
        unique_suggestions = []
        seen = set()
        for word, dist in suggestions:
            if word not in seen:
                seen.add(word)
                # Get definition if available
                definition = DEFINITIONS.get(word, "No definition available")
                unique_suggestions.append({
                    'word': word,
                    'definition': definition
                })
                if len(unique_suggestions) >= 5:
                    break
        
        return unique_suggestions

def run(server_class=HTTPServer, handler_class=SpellCheckHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting server on http://localhost:{port}...')
    print('Press Ctrl+C to stop the server')
    httpd.serve_forever()

if __name__ == '__main__':
    run()
