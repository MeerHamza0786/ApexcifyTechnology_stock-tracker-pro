"""
Backend Prices Module
Professional stock price management with enhanced features and data operations.
"""

from decimal import Decimal
from typing import Dict, Optional, List, Tuple
from datetime import datetime
import logging

# Setup logging
logger = logging.getLogger(__name__)


class StockNotFoundError(Exception):
    """Custom exception for stock not found errors."""
    pass


class StockPriceManager:
    """
    Manages stock prices and related operations.
    Provides comprehensive stock data management with sector categorization.
    """
    
    # Complete stock database with detailed information
    STOCK_DATABASE = {
        # Technology Sector
        "AAPL": {
            "price": Decimal("180.50"),
            "name": "Apple Inc.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Consumer electronics and software"
        },
        "MSFT": {
            "price": Decimal("380.25"),
            "name": "Microsoft Corp.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Software and cloud services"
        },
        "GOOGL": {
            "price": Decimal("140.30"),
            "name": "Alphabet Inc.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Internet services and products"
        },
        "META": {
            "price": Decimal("320.45"),
            "name": "Meta Platforms Inc.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Social media and technology"
        },
        "NVDA": {
            "price": Decimal("480.90"),
            "name": "NVIDIA Corp.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Graphics processing units"
        },
        "AMD": {
            "price": Decimal("125.60"),
            "name": "Advanced Micro Devices",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Semiconductor manufacturer"
        },
        "INTC": {
            "price": Decimal("45.20"),
            "name": "Intel Corp.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Semiconductor chip manufacturer"
        },
        "IBM": {
            "price": Decimal("150.35"),
            "name": "IBM Corp.",
            "sector": "Technology",
            "exchange": "NYSE",
            "description": "Technology and consulting"
        },
        "ORCL": {
            "price": Decimal("120.40"),
            "name": "Oracle Corp.",
            "sector": "Technology",
            "exchange": "NYSE",
            "description": "Database software and cloud"
        },
        "CSCO": {
            "price": Decimal("55.10"),
            "name": "Cisco Systems",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Networking hardware"
        },
        "CRM": {
            "price": Decimal("220.80"),
            "name": "Salesforce Inc.",
            "sector": "Technology",
            "exchange": "NYSE",
            "description": "Cloud-based CRM software"
        },
        "ADBE": {
            "price": Decimal("575.25"),
            "name": "Adobe Inc.",
            "sector": "Technology",
            "exchange": "NASDAQ",
            "description": "Creative software solutions"
        },
        
        # Finance Sector
        "JPM": {
            "price": Decimal("145.25"),
            "name": "JPMorgan Chase",
            "sector": "Finance",
            "exchange": "NYSE",
            "description": "Banking and financial services"
        },
        "BAC": {
            "price": Decimal("32.80"),
            "name": "Bank of America",
            "sector": "Finance",
            "exchange": "NYSE",
            "description": "Banking and financial services"
        },
        "V": {
            "price": Decimal("250.30"),
            "name": "Visa Inc.",
            "sector": "Finance",
            "exchange": "NYSE",
            "description": "Payment technology"
        },
        "MA": {
            "price": Decimal("380.60"),
            "name": "Mastercard Inc.",
            "sector": "Finance",
            "exchange": "NYSE",
            "description": "Payment processing services"
        },
        "PYPL": {
            "price": Decimal("65.40"),
            "name": "PayPal Holdings",
            "sector": "Finance",
            "exchange": "NASDAQ",
            "description": "Digital payment platform"
        },
        
        # E-commerce Sector
        "AMZN": {
            "price": Decimal("145.80"),
            "name": "Amazon.com Inc.",
            "sector": "E-commerce",
            "exchange": "NASDAQ",
            "description": "Online retail and cloud services"
        },
        "SHOP": {
            "price": Decimal("72.35"),
            "name": "Shopify Inc.",
            "sector": "E-commerce",
            "exchange": "NYSE",
            "description": "E-commerce platform"
        },
        
        # Entertainment Sector
        "NFLX": {
            "price": Decimal("420.15"),
            "name": "Netflix Inc.",
            "sector": "Entertainment",
            "exchange": "NASDAQ",
            "description": "Streaming entertainment"
        },
        "DIS": {
            "price": Decimal("95.50"),
            "name": "Walt Disney Co.",
            "sector": "Entertainment",
            "exchange": "NYSE",
            "description": "Entertainment and media"
        },
        "SPOT": {
            "price": Decimal("188.90"),
            "name": "Spotify Technology",
            "sector": "Entertainment",
            "exchange": "NYSE",
            "description": "Music streaming service"
        },
        
        # Automotive Sector
        "TSLA": {
            "price": Decimal("250.75"),
            "name": "Tesla Inc.",
            "sector": "Automotive",
            "exchange": "NASDAQ",
            "description": "Electric vehicles and energy"
        },
        
        # Transportation Sector
        "UBER": {
            "price": Decimal("62.40"),
            "name": "Uber Technologies",
            "sector": "Transportation",
            "exchange": "NYSE",
            "description": "Ride-sharing platform"
        },
        
        # Retail Sector
        "WMT": {
            "price": Decimal("160.70"),
            "name": "Walmart Inc.",
            "sector": "Retail",
            "exchange": "NYSE",
            "description": "Retail corporation"
        },
    }
    
    def __init__(self):
        """Initialize the stock price manager."""
        self.last_updated = datetime.now()
        logger.info(f"StockPriceManager initialized with {len(self.STOCK_DATABASE)} stocks")
    
    def get_stock_price(self, symbol: str) -> Optional[Decimal]:
        """
        Get the price of a stock by its symbol.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            
        Returns:
            Stock price as Decimal, or None if symbol not found
            
        Example:
            >>> manager = StockPriceManager()
            >>> price = manager.get_stock_price('AAPL')
            >>> print(price)
            180.50
        """
        symbol = symbol.upper().strip()
        stock_data = self.STOCK_DATABASE.get(symbol)
        
        if stock_data:
            logger.debug(f"Retrieved price for {symbol}: {stock_data['price']}")
            return stock_data["price"]
        
        logger.warning(f"Stock symbol not found: {symbol}")
        return None
    
    def get_stock_info(self, symbol: str) -> Optional[Dict]:
        """
        Get complete information about a stock.
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Dictionary with stock information or None
            
        Example:
            >>> manager = StockPriceManager()
            >>> info = manager.get_stock_info('AAPL')
            >>> print(info['name'])
            Apple Inc.
        """
        symbol = symbol.upper().strip()
        stock_data = self.STOCK_DATABASE.get(symbol)
        
        if stock_data:
            return {
                "symbol": symbol,
                "price": float(stock_data["price"]),
                "name": stock_data["name"],
                "sector": stock_data["sector"],
                "exchange": stock_data.get("exchange", "N/A"),
                "description": stock_data.get("description", "")
            }
        
        return None
    
    def get_all_stocks(self, include_details: bool = True) -> Dict:
        """
        Get all available stocks with their information.
        
        Args:
            include_details: If True, include full details; if False, only price
            
        Returns:
            Dictionary of all stock symbols and their data
            
        Example:
            >>> manager = StockPriceManager()
            >>> stocks = manager.get_all_stocks()
            >>> len(stocks)
            25
        """
        if include_details:
            return {
                symbol: {
                    "price": float(data["price"]),
                    "name": data["name"],
                    "sector": data["sector"],
                    "exchange": data.get("exchange", "N/A"),
                    "description": data.get("description", "")
                }
                for symbol, data in self.STOCK_DATABASE.items()
            }
        else:
            return {
                symbol: float(data["price"])
                for symbol, data in self.STOCK_DATABASE.items()
            }
    
    def get_stocks_by_sector(self, sector: str) -> List[Dict]:
        """
        Get all stocks in a specific sector.
        
        Args:
            sector: Sector name (e.g., 'Technology')
            
        Returns:
            List of stocks in the sector
            
        Example:
            >>> manager = StockPriceManager()
            >>> tech_stocks = manager.get_stocks_by_sector('Technology')
            >>> len(tech_stocks)
            12
        """
        sector_lower = sector.lower()
        results = []
        
        for symbol, data in self.STOCK_DATABASE.items():
            if data["sector"].lower() == sector_lower:
                results.append({
                    "symbol": symbol,
                    "price": float(data["price"]),
                    "name": data["name"],
                    "sector": data["sector"],
                    "exchange": data.get("exchange", "N/A"),
                    "description": data.get("description", "")
                })
        
        logger.debug(f"Found {len(results)} stocks in sector: {sector}")
        return results
    
    def get_stocks_by_exchange(self, exchange: str) -> List[Dict]:
        """
        Get all stocks on a specific exchange.
        
        Args:
            exchange: Exchange name (e.g., 'NASDAQ', 'NYSE')
            
        Returns:
            List of stocks on the exchange
        """
        exchange_upper = exchange.upper()
        results = []
        
        for symbol, data in self.STOCK_DATABASE.items():
            if data.get("exchange", "").upper() == exchange_upper:
                results.append({
                    "symbol": symbol,
                    "price": float(data["price"]),
                    "name": data["name"],
                    "sector": data["sector"],
                    "exchange": data["exchange"]
                })
        
        return results
    
    def get_available_sectors(self) -> List[str]:
        """
        Get list of all available sectors.
        
        Returns:
            List of unique sector names
            
        Example:
            >>> manager = StockPriceManager()
            >>> sectors = manager.get_available_sectors()
            >>> print(sectors)
            ['Automotive', 'E-commerce', 'Entertainment', ...]
        """
        sectors = set(data["sector"] for data in self.STOCK_DATABASE.values())
        return sorted(list(sectors))
    
    def get_available_exchanges(self) -> List[str]:
        """
        Get list of all available exchanges.
        
        Returns:
            List of unique exchange names
        """
        exchanges = set(data.get("exchange", "N/A") for data in self.STOCK_DATABASE.values())
        return sorted(list(exchanges))
    
    def is_valid_stock(self, symbol: str) -> bool:
        """
        Check if a stock symbol exists in the database.
        
        Args:
            symbol: Stock symbol to check
            
        Returns:
            True if stock exists, False otherwise
            
        Example:
            >>> manager = StockPriceManager()
            >>> manager.is_valid_stock('AAPL')
            True
            >>> manager.is_valid_stock('XYZ')
            False
        """
        return symbol.upper().strip() in self.STOCK_DATABASE
    
    def search_stocks(self, query: str) -> List[Dict]:
        """
        Search for stocks by symbol, name, or sector.
        
        Args:
            query: Search query string
            
        Returns:
            List of matching stocks
            
        Example:
            >>> manager = StockPriceManager()
            >>> results = manager.search_stocks('apple')
            >>> results[0]['symbol']
            'AAPL'
        """
        query = query.lower()
        results = []
        
        for symbol, data in self.STOCK_DATABASE.items():
            if (query in symbol.lower() or 
                query in data["name"].lower() or 
                query in data["sector"].lower() or
                query in data.get("description", "").lower()):
                
                results.append({
                    "symbol": symbol,
                    "price": float(data["price"]),
                    "name": data["name"],
                    "sector": data["sector"],
                    "exchange": data.get("exchange", "N/A"),
                    "description": data.get("description", ""),
                    "relevance": self._calculate_relevance(query, symbol, data)
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x["relevance"], reverse=True)
        
        logger.info(f"Search for '{query}' returned {len(results)} results")
        return results
    
    def _calculate_relevance(self, query: str, symbol: str, data: Dict) -> int:
        """
        Calculate search relevance score.
        
        Args:
            query: Search query
            symbol: Stock symbol
            data: Stock data dictionary
            
        Returns:
            Relevance score (higher is better)
        """
        score = 0
        query_lower = query.lower()
        
        # Exact symbol match
        if query_lower == symbol.lower():
            score += 100
        elif query_lower in symbol.lower():
            score += 50
        
        # Name match
        if query_lower == data["name"].lower():
            score += 80
        elif query_lower in data["name"].lower():
            score += 40
        
        # Sector match
        if query_lower in data["sector"].lower():
            score += 30
        
        # Description match
        if query_lower in data.get("description", "").lower():
            score += 20
        
        return score
    
    def get_price_statistics(self) -> Dict:
        """
        Get statistical information about all stock prices.
        
        Returns:
            Dictionary with min, max, average prices and more
            
        Example:
            >>> manager = StockPriceManager()
            >>> stats = manager.get_price_statistics()
            >>> print(f"Average: ${stats['avg_price']:.2f}")
        """
        prices = [float(data["price"]) for data in self.STOCK_DATABASE.values()]
        
        if not prices:
            return {}
        
        return {
            "min_price": min(prices),
            "max_price": max(prices),
            "avg_price": sum(prices) / len(prices),
            "median_price": sorted(prices)[len(prices) // 2],
            "total_stocks": len(prices),
            "total_value": sum(prices),
            "price_range": max(prices) - min(prices)
        }
    
    def get_sector_statistics(self) -> Dict[str, Dict]:
        """
        Get statistics for each sector.
        
        Returns:
            Dictionary with sector statistics
        """
        sector_stats = {}
        
        for sector in self.get_available_sectors():
            stocks = self.get_stocks_by_sector(sector)
            prices = [stock["price"] for stock in stocks]
            
            sector_stats[sector] = {
                "count": len(stocks),
                "avg_price": sum(prices) / len(prices) if prices else 0,
                "min_price": min(prices) if prices else 0,
                "max_price": max(prices) if prices else 0,
                "total_value": sum(prices)
            }
        
        return sector_stats
    
    def get_price_range_stocks(self, min_price: float, max_price: float) -> List[Dict]:
        """
        Get stocks within a price range.
        
        Args:
            min_price: Minimum price
            max_price: Maximum price
            
        Returns:
            List of stocks in the price range
        """
        results = []
        
        for symbol, data in self.STOCK_DATABASE.items():
            price = float(data["price"])
            if min_price <= price <= max_price:
                results.append({
                    "symbol": symbol,
                    "price": price,
                    "name": data["name"],
                    "sector": data["sector"]
                })
        
        return sorted(results, key=lambda x: x["price"])
    
    def get_stock_count(self) -> int:
        """Get total number of stocks in database."""
        return len(self.STOCK_DATABASE)
    
    def refresh_data(self):
        """
        Refresh data timestamp.
        In a real application, this would fetch new prices from an API.
        """
        self.last_updated = datetime.now()
        logger.info("Stock data refreshed")


# Legacy support - maintain backward compatibility with original code
STOCK_PRICES = {
    symbol: float(data["price"]) 
    for symbol, data in StockPriceManager.STOCK_DATABASE.items()
}


def get_stock_price(symbol: str) -> Optional[float]:
    """
    Legacy function for backward compatibility.
    
    Args:
        symbol: Stock symbol
        
    Returns:
        Stock price as float or None
    """
    manager = StockPriceManager()
    price = manager.get_stock_price(symbol)
    return float(price) if price else None


def is_valid_stock(symbol: str) -> bool:
    """
    Legacy function for backward compatibility.
    
    Args:
        symbol: Stock symbol
        
    Returns:
        True if stock exists
    """
    manager = StockPriceManager()
    return manager.is_valid_stock(symbol)


def get_all_stocks() -> Dict:
    """Legacy function for backward compatibility."""
    return STOCK_PRICES.copy()


# Export main classes and functions
__all__ = [
    'StockPriceManager', 
    'StockNotFoundError',
    'STOCK_PRICES', 
    'get_stock_price', 
    'is_valid_stock',
    'get_all_stocks'
]