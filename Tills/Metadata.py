#!/usr/bin/env python3
# Metadata Extractor Module

import os
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
from colorama import Fore, Style

class MetadataExtractor:
    def __init__(self):
        pass
        
    def get_gps_coordinates(self, exif_data):
        """Extract GPS coordinates from EXIF"""
        if not exif_data:
            return None
            
        gps_info = {}
        for tag, value in exif_data.items():
            tag_name = TAGS.get(tag, tag)
            if tag_name == 'GPSInfo':
                for gps_tag, gps_value in value.items():
                    gps_tag_name = GPSTAGS.get(gps_tag, gps_tag)
                    gps_info[gps_tag_name] = gps_value
                    
        if 'GPSLatitude' in gps_info and 'GPSLongitude' in gps_info:
            lat = gps_info['GPSLatitude']
            lon = gps_info['GPSLongitude']
            
            lat_ref = gps_info.get('GPSLatitudeRef', 'N')
            lon_ref = gps_info.get('GPSLongitudeRef', 'E')
            
            latitude = self.convert_to_degrees(lat)
            longitude = self.convert_to_degrees(lon)
            
            if lat_ref == 'S':
                latitude = -latitude
            if lon_ref == 'W':
                longitude = -longitude
                
            return {"lat": latitude, "lon": longitude}
            
        return None
        
    def convert_to_degrees(self, value):
        """Convert GPS coordinates to degrees"""
        d = float(value[0])
        m = float(value[1])
        s = float(value[2])
        return d + (m / 60.0) + (s / 3600.0)
        
    def extract(self, image_path):
        """Extract metadata from image"""
        results = {
            "file": image_path,
            "size": os.path.getsize(image_path) if os.path.exists(image_path) else 0,
            "exif": {},
            "gps": None
        }
        
        try:
            img = Image.open(image_path)
            exif_data = img._getexif()
            
            if exif_data:
                for tag_id, value in exif_data.items():
                    tag_name = TAGS.get(tag_id, tag_id)
                    results['exif'][tag_name] = str(value)
                    
            results['gps'] = self.get_gps_coordinates(exif_data)
            
        except Exception as e:
            results['error'] = str(e)
            
        # Format output
        formatted = f"""
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.GREEN}METADATA EXTRACTOR - {os.path.basename(image_path)}
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.CYAN}File: {Fore.WHITE}{results['file']}
{Fore.CYAN}Size: {Fore.WHITE}{results['size']} bytes
{Fore.YELLOW}───────────────────────────────────────────────────────────────
{Fore.GREEN}EXIF DATA
{Fore.YELLOW}───────────────────────────────────────────────────────────────{Style.RESET_ALL}
"""
        
        for key, value in results['exif'].items():
            if len(value) > 100:
                value = value[:100] + "..."
            formatted += f"\n{Fore.WHITE}  • {Fore.CYAN}{key}: {Fore.WHITE}{value}"
            
        if results['gps']:
            formatted += f"""
\n{Fore.YELLOW}───────────────────────────────────────────────────────────────
{Fore.GREEN}GPS COORDINATES
{Fore.YELLOW}───────────────────────────────────────────────────────────────
{Fore.CYAN}Latitude: {Fore.WHITE}{results['gps']['lat']}
{Fore.CYAN}Longitude: {Fore.WHITE}{results['gps']['lon']}
{Fore.CYAN}Google Maps: {Fore.BLUE}https://maps.google.com/?q={results['gps']['lat']},{results['gps']['lon']}
{Fore.CYAN}OpenStreetMap: {Fore.BLUE}https://www.openstreetmap.org/?mlat={results['gps']['lat']}&mlon={results['gps']['lon']}
"""
            
        formatted += f"\n\n{Fore.YELLOW}───────────────────────────────────────────────────────────────{Style.RESET_ALL}"
        
        return {
            "formatted": formatted,
            "raw": results
        }