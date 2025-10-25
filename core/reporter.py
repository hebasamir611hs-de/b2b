"""
Reporter Module - تقرير النتائج
يستخدم لتجميع وإدارة نتائج الاختبارات
"""

import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

class Reporter:
    """Main Reporter Class for managing test results"""
    
    def __init__(self):
        self.test_results = {}
        self.current_test = None
        self.logger = logging.getLogger(__name__)
        
    def start_test(self, test_name: str):
        """Start a new test"""
        self.current_test = test_name
        self.test_results[test_name] = {
            'start_time': datetime.now().isoformat(),
            'status': 'running',
            'steps': [],
            'data': {},
            'errors': []
        }
        self.logger.info(f"Started test: {test_name}")
        
    def end_test(self, status: str = 'passed'):
        """End the current test"""
        if self.current_test and self.current_test in self.test_results:
            self.test_results[self.current_test]['end_time'] = datetime.now().isoformat()
            self.test_results[self.current_test]['status'] = status
            self.logger.info(f"Ended test: {self.current_test} with status: {status}")
            
    def add_step(self, step_description: str, status: str = 'passed'):
        """Add a step to the current test"""
        if self.current_test and self.current_test in self.test_results:
            self.test_results[self.current_test]['steps'].append({
                'description': step_description,
                'status': status,
                'timestamp': datetime.now().isoformat()
            })
            
    def add_data(self, key: str, value: Any):
        """Add data to the current test"""
        if self.current_test and self.current_test in self.test_results:
            self.test_results[self.current_test]['data'][key] = value
            
    def add_error(self, error_message: str):
        """Add an error to the current test"""
        if self.current_test and self.current_test in self.test_results:
            self.test_results[self.current_test]['errors'].append({
                'message': error_message,
                'timestamp': datetime.now().isoformat()
            })
            
    def log_info(self, message: str):
        """Log an info message"""
        self.logger.info(message)
        
    def log_error(self, message: str):
        """Log an error message"""
        self.logger.error(message)
        self.add_error(message)
        
    def get_results(self) -> Dict[str, Any]:
        """Get all test results"""
        return self.test_results
        
    def save_results(self, file_path: str):
        """Save results to a JSON file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.test_results, f, ensure_ascii=False, indent=2)
            self.logger.info(f"Results saved to {file_path}")
        except Exception as e:
            self.logger.error(f"Failed to save results: {str(e)}")