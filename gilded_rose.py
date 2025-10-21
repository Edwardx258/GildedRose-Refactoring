# -*- coding: utf-8 -*-

# Quality constraints
MAX_QUALITY = 50
MIN_QUALITY = 0
QUALITY_DEGRADATION = 1
QUALITY_IMPROVEMENT = 1

# Special items
AGED_BRIE = "Aged Brie"
SULFURAS = "Sulfuras, Hand of Ragnaros"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"

# Backstage pass thresholds
BACKSTAGE_FIRST_THRESHOLD = 11  # 10 days or less
BACKSTAGE_SECOND_THRESHOLD = 6   # 5 days or less

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose(object):

    def __init__(self, items):
        self.items = items
    
    # Helper methods for quality management
    def increase_quality(self, item, amount=1):
        """Increase quality by amount, respecting MAX_QUALITY"""
        for _ in range(amount):
            if item.quality < MAX_QUALITY:
                item.quality += QUALITY_IMPROVEMENT
    
    def decrease_quality(self, item, amount=1):
        """Decrease quality by amount, respecting MIN_QUALITY"""
        for _ in range(amount):
            if item.quality > MIN_QUALITY:
                item.quality -= QUALITY_DEGRADATION
    
    def decrease_sell_in(self, item):
        """Decrease sell_in by 1, unless item is legendary"""
        if not self.is_legendary(item):
            item.sell_in -= 1
    
    # Helper methods for item type checking
    def is_legendary(self, item):
        """Check if item is legendary (Sulfuras)"""
        return item.name == SULFURAS
    
    def is_aged_brie(self, item):
        """Check if item is Aged Brie"""
        return item.name == AGED_BRIE
    
    def is_backstage_pass(self, item):
        """Check if item is Backstage pass"""
        return item.name == BACKSTAGE_PASSES
    
    def is_normal_item(self, item):
        """Check if item is a normal item"""
        return not (self.is_aged_brie(item) or 
                   self.is_backstage_pass(item) or 
                   self.is_legendary(item))

    def update_quality(self):
        for item in self.items:
            # Update quality before sell date
            self.update_quality_before_sell_date(item)
            
            # Decrease sell_in
            self.decrease_sell_in(item)
            
            # Update quality after sell date (if expired)
            if item.sell_in < 0:
                self.update_quality_after_sell_date(item)
    
    def update_quality_before_sell_date(self, item):
        """Update item quality before sell date"""
        if self.is_legendary(item):
            return  # Legendary items never change
        
        if self.is_aged_brie(item):
            self.increase_quality(item)
        
        elif self.is_backstage_pass(item):
            self.increase_quality(item)
            # Additional increases based on days remaining
            if item.sell_in < BACKSTAGE_FIRST_THRESHOLD:
                self.increase_quality(item)
            if item.sell_in < BACKSTAGE_SECOND_THRESHOLD:
                self.increase_quality(item)
        
        elif self.is_normal_item(item):
            self.decrease_quality(item)
    
    def update_quality_after_sell_date(self, item):
        """Update item quality after sell date (expired)"""
        if self.is_legendary(item):
            return  # Legendary items never change
        
        if self.is_aged_brie(item):
            self.increase_quality(item)
        
        elif self.is_backstage_pass(item):
            item.quality = 0  # Backstage passes become worthless
        
        elif self.is_normal_item(item):
            self.decrease_quality(item)
