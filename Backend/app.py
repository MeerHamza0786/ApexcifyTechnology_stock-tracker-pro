"""
Stock Tracker Web Application
A professional Flask-based application for tracking and analyzing stock investments.
Enhanced with improved architecture, validation, and error handling.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from datetime import datetime
from decimal import Decimal, InvalidOperation
import csv
import io
import json
import os
from typing import Dict, List, Tuple, Optional
from prices import StockPriceManager
from validators import InputValidator
from exporters import ReportExporter

# Get the base directory (parent of Backend)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_DIR = os.path.join(BASE_DIR, 'Frontend', 'templates')
STATIC_DIR = os.path.join(BASE_DIR, 'Frontend', 'static')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)
app.secret_key = 'your-secret-key-change-in-production-use-env-variable'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max request size

# Initialize managers
price_manager = StockPriceManager()
validator = InputValidator()
exporter = ReportExporter()


@app.route('/')
def index():
    """Render the main page with stock input form and available stocks."""
    stocks = price_manager.get_all_stocks()
    stock_count = len(stocks)
    return render_template('index.html', stocks=stocks, stock_count=stock_count)


@app.route('/calculate', methods=['POST'])
def calculate():
    """
    Calculate total investment value from user input.
    Validates input and returns detailed breakdown.
    """
    try:
        raw_input = request.form.get('stocks', '').strip()
        
        if not raw_input:
            flash('Please enter at least one stock with quantity.', 'error')
            return redirect(url_for('index'))
        
        # Validate and parse input
        validation_result = validator.validate_stock_input(raw_input)
        
        if not validation_result['valid']:
            for error in validation_result['errors']:
                flash(error, 'error')
            return redirect(url_for('index'))
        
        # Process valid entries
        investment_details = []
        total_investment = Decimal('0')
        total_shares = 0
        errors = []
        
        for entry in validation_result['entries']:
            symbol = entry['symbol']
            quantity = entry['quantity']
            
            if not price_manager.is_valid_stock(symbol):
                errors.append(f'Stock symbol "{symbol}" not found in database.')
                continue
            
            price = price_manager.get_stock_price(symbol)
            value = price * quantity
            total_investment += value
            total_shares += quantity
            
            investment_details.append({
                'symbol': symbol,
                'quantity': float(quantity),
                'price': float(price),
                'value': float(value)
            })
        
        # Display any errors
        for error in errors:
            flash(error, 'error')
        
        if not investment_details:
            flash('No valid stocks were processed. Please check your input.', 'error')
            return redirect(url_for('index'))
        
        # Calculate portfolio statistics
        avg_value_per_stock = total_investment / len(investment_details)
        
        # Prepare result data
        result_data = {
            'details': investment_details,
            'total': float(total_investment),
            'total_shares': total_shares,
            'avg_value': float(avg_value_per_stock),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'count': len(investment_details)
        }
        
        # Calculate allocation percentages
        for detail in result_data['details']:
            detail['allocation'] = (detail['value'] / result_data['total']) * 100
        
        flash(f'Successfully calculated portfolio value: ${total_investment:,.2f}', 'success')
        return render_template('result.html', result=result_data)
    
    except Exception as e:
        app.logger.error(f'Error in calculate route: {str(e)}')
        flash('An unexpected error occurred while processing your request.', 'error')
        return redirect(url_for('index'))


@app.route('/export/txt', methods=['POST'])
def export_txt():
    """Export investment results to a professionally formatted text file."""
    try:
        details = json.loads(request.form.get('details', '[]'))
        total = float(request.form.get('total', '0'))
        timestamp = request.form.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        
        content = exporter.export_to_txt(details, total, timestamp)
        
        mem = io.BytesIO()
        mem.write(content.encode('utf-8'))
        mem.seek(0)
        
        filename = f"stock_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        return send_file(
            mem,
            mimetype='text/plain',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        app.logger.error(f'Error exporting to TXT: {str(e)}')
        flash('Error exporting to TXT format.', 'error')
        return redirect(url_for('index'))


@app.route('/export/csv', methods=['POST'])
def export_csv():
    """Export investment results to a CSV file."""
    try:
        details = json.loads(request.form.get('details', '[]'))
        total = float(request.form.get('total', '0'))
        timestamp = request.form.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        
        content = exporter.export_to_csv(details, total, timestamp)
        
        mem = io.BytesIO()
        mem.write(content.encode('utf-8'))
        mem.seek(0)
        
        filename = f"stock_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        return send_file(
            mem,
            mimetype='text/csv',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        app.logger.error(f'Error exporting to CSV: {str(e)}')
        flash('Error exporting to CSV format.', 'error')
        return redirect(url_for('index'))


@app.route('/export/json', methods=['POST'])
def export_json():
    """Export investment results to a JSON file."""
    try:
        details = json.loads(request.form.get('details', '[]'))
        total = float(request.form.get('total', '0'))
        timestamp = request.form.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        
        content = exporter.export_to_json(details, total, timestamp)
        
        mem = io.BytesIO()
        mem.write(content.encode('utf-8'))
        mem.seek(0)
        
        filename = f"stock_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        return send_file(
            mem,
            mimetype='application/json',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        app.logger.error(f'Error exporting to JSON: {str(e)}')
        flash('Error exporting to JSON format.', 'error')
        return redirect(url_for('index'))


@app.route('/api/stocks', methods=['GET'])
def api_stocks():
    """API endpoint to get all available stocks with metadata."""
    stocks = price_manager.get_all_stocks()
    return jsonify({
        'success': True,
        'count': len(stocks),
        'stocks': stocks,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/price/<symbol>', methods=['GET'])
def api_price(symbol):
    """API endpoint to get price for a specific stock."""
    price = price_manager.get_stock_price(symbol)
    if price:
        return jsonify({
            'success': True,
            'symbol': symbol.upper(),
            'price': float(price),
            'timestamp': datetime.now().isoformat()
        })
    return jsonify({
        'success': False,
        'error': 'Stock not found'
    }), 404


@app.route('/api/validate', methods=['POST'])
def api_validate():
    """API endpoint to validate stock input without calculating."""
    data = request.get_json()
    if not data or 'stocks' not in data:
        return jsonify({'success': False, 'error': 'Missing stocks data'}), 400
    
    result = validator.validate_stock_input(data['stocks'])
    return jsonify({
        'success': result['valid'],
        'valid': result['valid'],
        'entries': result['entries'],
        'errors': result['errors']
    })


@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API endpoint for programmatic portfolio calculation."""
    data = request.get_json()
    if not data or 'stocks' not in data:
        return jsonify({'success': False, 'error': 'Missing stocks data'}), 400
    
    try:
        validation_result = validator.validate_stock_input(data['stocks'])
        
        if not validation_result['valid']:
            return jsonify({
                'success': False,
                'errors': validation_result['errors']
            }), 400
        
        investment_details = []
        total_investment = Decimal('0')
        
        for entry in validation_result['entries']:
            symbol = entry['symbol']
            quantity = entry['quantity']
            
            if not price_manager.is_valid_stock(symbol):
                continue
            
            price = price_manager.get_stock_price(symbol)
            value = price * quantity
            total_investment += value
            
            investment_details.append({
                'symbol': symbol,
                'quantity': float(quantity),
                'price': float(price),
                'value': float(value),
                'allocation': 0
            })
        
        # Calculate allocations
        for detail in investment_details:
            detail['allocation'] = (detail['value'] / float(total_investment)) * 100
        
        return jsonify({
            'success': True,
            'details': investment_details,
            'total': float(total_investment),
            'count': len(investment_details),
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Custom 404 error handler."""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """Custom 500 error handler."""
    app.logger.error(f'Internal error: {str(error)}')
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)