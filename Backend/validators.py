"""
Input Validation Module
Comprehensive input validation and sanitization for stock tracker application.
"""

import re
from decimal import Decimal, InvalidOperation
from typing import Dict, List, Optional, Tuple
import logging

# Setup logging
logger = logging.getLogger(__name__)


class InputValidator:
    """
    Validates and sanitizes stock input data.
    Provides comprehensive validation with security features.
    """
    
    # Validation constants
    MIN_QUANTITY = Decimal('0.0001')
    MAX_QUANTITY = Decimal('1000000')
    MAX_ENTRIES = 50
    SYMBOL_PATTERN = re.compile(r'^[A-Z]{1,5}$')
    ENTRY_PATTERN = re.compile(r'([A-Z]{1,5})\s*:\s*(\d+(?:\.\d+)?)', re.IGNORECASE)
    
    def __init__(self):
        """Initialize the validator."""
        logger.info("InputValidator initialized")
    
    def validate_stock_input(self, raw_input: str) -> Dict:
        """
        Validate and parse stock input string.
        
        Args:
            raw_input: Input string in format "SYMBOL:QUANTITY, SYMBOL:QUANTITY, ..."
            
        Returns:
            Dictionary with keys:
                - valid: bool - Whether input is valid
                - entries: List[Dict] - Parsed entries with symbol and quantity
                - errors: List[str] - List of error messages
                
        Example:
            >>> validator = InputValidator()
            >>> result = validator.validate_stock_input("AAPL:10, TSLA:5")
            >>> result['valid']
            True
            >>> len(result['entries'])
            2
        """
        errors = []
        entries = []
        seen_symbols = set()
        
        if not raw_input or not raw_input.strip():
            return {
                'valid': False,
                'entries': [],
                'errors': ['Input cannot be empty. Please enter at least one stock with quantity.']
            }
        
        # Sanitize input
        sanitized = self.sanitize_input(raw_input)
        
        # Parse entries using regex
        matches = self.ENTRY_PATTERN.findall(sanitized)
        
        if not matches:
            return {
                'valid': False,
                'entries': [],
                'errors': ['No valid stock entries found. Format: SYMBOL:QUANTITY (e.g., AAPL:10, TSLA:5)']
            }
        
        # Check max entries limit
        if len(matches) > self.MAX_ENTRIES:
            errors.append(f'Too many entries. Maximum {self.MAX_ENTRIES} stocks allowed per calculation.')
            matches = matches[:self.MAX_ENTRIES]
        
        # Validate each entry
        for symbol, quantity_str in matches:
            symbol = symbol.upper().strip()
            quantity_str = quantity_str.strip()
            
            # Validate symbol
            symbol_validation = self.validate_symbol(symbol)
            if not symbol_validation['valid']:
                errors.extend(symbol_validation['errors'])
                continue
            
            # Check for duplicates
            if symbol in seen_symbols:
                errors.append(f'Duplicate stock symbol "{symbol}". Each stock can only appear once.')
                continue
            
            # Validate quantity
            quantity_validation = self.validate_quantity(quantity_str)
            if not quantity_validation['valid']:
                errors.append(f'Invalid quantity for {symbol}: {quantity_validation["errors"][0]}')
                continue
            
            # Add valid entry
            entries.append({
                'symbol': symbol,
                'quantity': quantity_validation['quantity']
            })
            seen_symbols.add(symbol)
        
        # Determine if input is valid
        is_valid = len(entries) > 0 and len(errors) == 0
        
        if not entries:
            errors.insert(0, 'No valid stock entries were found. Please check your input format.')
        
        logger.info(f"Validated input: {len(entries)} valid entries, {len(errors)} errors")
        
        return {
            'valid': is_valid,
            'entries': entries,
            'errors': errors
        }
    
    def validate_symbol(self, symbol: str) -> Dict:
        """
        Validate stock symbol format.
        
        Args:
            symbol: Stock symbol to validate
            
        Returns:
            Dictionary with 'valid' bool and 'errors' list
            
        Example:
            >>> validator = InputValidator()
            >>> validator.validate_symbol('AAPL')
            {'valid': True, 'errors': []}
            >>> validator.validate_symbol('INVALID123')
            {'valid': False, 'errors': ['Invalid symbol format...']}
        """
        errors = []
        
        if not symbol:
            errors.append('Stock symbol cannot be empty.')
            return {'valid': False, 'errors': errors}
        
        symbol = symbol.upper().strip()
        
        # Check length
        if len(symbol) < 1 or len(symbol) > 5:
            errors.append(f'Stock symbol must be 1-5 characters. Got: "{symbol}"')
        
        # Check format (letters only)
        if not self.SYMBOL_PATTERN.match(symbol):
            errors.append(f'Stock symbol must contain only uppercase letters. Got: "{symbol}"')
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }
    
    def validate_quantity(self, quantity_str: str) -> Dict:
        """
        Validate stock quantity.
        
        Args:
            quantity_str: Quantity as string
            
        Returns:
            Dictionary with 'valid' bool, 'quantity' Decimal (if valid), and 'errors' list
            
        Example:
            >>> validator = InputValidator()
            >>> result = validator.validate_quantity('10.5')
            >>> result['valid']
            True
            >>> result['quantity']
            Decimal('10.5')
        """
        errors = []
        
        if not quantity_str or not quantity_str.strip():
            errors.append('Quantity cannot be empty.')
            return {'valid': False, 'errors': errors, 'quantity': None}
        
        try:
            quantity = Decimal(quantity_str.strip())
            
            # Check range
            if quantity < self.MIN_QUANTITY:
                errors.append(f'Quantity must be at least {self.MIN_QUANTITY}. Got: {quantity}')
            
            if quantity > self.MAX_QUANTITY:
                errors.append(f'Quantity cannot exceed {self.MAX_QUANTITY:,}. Got: {quantity}')
            
            # Check for negative
            if quantity < 0:
                errors.append('Quantity cannot be negative.')
            
            if len(errors) == 0:
                return {
                    'valid': True,
                    'quantity': quantity,
                    'errors': []
                }
            else:
                return {
                    'valid': False,
                    'quantity': None,
                    'errors': errors
                }
                
        except (InvalidOperation, ValueError) as e:
            errors.append(f'Invalid quantity format: "{quantity_str}". Must be a valid number.')
            return {
                'valid': False,
                'quantity': None,
                'errors': errors
            }
    
    def sanitize_input(self, raw_input: str) -> str:
        """
        Sanitize input string for security.
        Removes potentially dangerous characters while preserving valid format.
        
        Args:
            raw_input: Raw input string
            
        Returns:
            Sanitized string
            
        Example:
            >>> validator = InputValidator()
            >>> validator.sanitize_input("AAPL:10, TSLA:5")
            'AAPL:10, TSLA:5'
        """
        if not raw_input:
            return ''
        
        # Remove null bytes and control characters (except newlines, tabs, spaces)
        sanitized = ''.join(
            char for char in raw_input 
            if ord(char) >= 32 or char in '\n\t'
        )
        
        # Normalize whitespace (replace multiple spaces with single space)
        sanitized = re.sub(r'\s+', ' ', sanitized)
        
        # Remove any characters that aren't alphanumeric, colon, comma, semicolon, pipe, period, or whitespace
        sanitized = re.sub(r'[^A-Za-z0-9:,\s;|.]', '', sanitized)
        
        logger.debug(f"Sanitized input: {len(raw_input)} -> {len(sanitized)} characters")
        
        return sanitized.strip()
    
    def parse_entry(self, entry_str: str) -> Optional[Tuple[str, str]]:
        """
        Parse a single entry string into symbol and quantity.
        
        Args:
            entry_str: Entry string like "AAPL:10"
            
        Returns:
            Tuple of (symbol, quantity_str) or None if invalid
            
        Example:
            >>> validator = InputValidator()
            >>> validator.parse_entry("AAPL:10")
            ('AAPL', '10')
        """
        match = self.ENTRY_PATTERN.match(entry_str.strip())
        if match:
            return (match.group(1).upper(), match.group(2))
        return None


# Export main class
__all__ = ['InputValidator']

