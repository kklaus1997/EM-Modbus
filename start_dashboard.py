#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Start-Skript für MRA4 Dashboard
Prüft Abhängigkeiten und startet die Anwendung
"""

import subprocess
import sys
import os
import argparse

def check_dependencies():
    """Prüft und installiert fehlende Abhängigkeiten"""
    try:
        import pkg_resources

        # requirements.txt lesen
        with open('requirements.txt', 'r') as f:
            requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

        # Fehlende Pakete finden
        missing = []
        for req in requirements:
            try:
                pkg_resources.require(req)
            except:
                missing.append(req)

        # Fehlende Pakete installieren
        if missing:
            print(f"Installiere fehlende Abhängigkeiten: {', '.join(missing)}")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing)
            print("Abhängigkeiten installiert!\n")

    except Exception as e:
        print(f"Warnung: Abhängigkeiten konnten nicht automatisch installiert werden: {e}")
        print("Bitte führen Sie manuell aus: pip install -r requirements.txt\n")

def set_config_value(key, value, label):
    """Einen Config-Wert persistent in config.json speichern"""
    from config_manager import get_config_manager
    cfg = get_config_manager()
    old_val = cfg.get(key, '?')
    cfg.set(key, value)
    print(f"{label} geändert: {old_val} -> {value} (gespeichert in config.json)")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='MRA4 Dashboard starten')
    parser.add_argument('--unit-id', type=int, metavar='ID',
                        help='Modbus Unit ID setzen und persistent speichern (z.B. --unit-id 2)')
    parser.add_argument('--modbus-timeout', type=int, metavar='SEK',
                        help='Modbus Verbindungs-Timeout in Sekunden (z.B. --modbus-timeout 10)')
    args = parser.parse_args()

    if args.unit_id is not None:
        set_config_value('modbus.unit_id', args.unit_id, 'Unit ID')

    if args.modbus_timeout is not None:
        set_config_value('modbus_timeout', args.modbus_timeout, 'Modbus Timeout')

    print("="*60)
    print("MRA4 Dashboard wird gestartet...")
    print("="*60)
    print()

    # Abhängigkeiten prüfen
    check_dependencies()

    # Anwendung starten
    print("Dashboard startet...")
    print("Browser öffnet automatisch auf http://127.0.0.1:8050")
    print()
    print("Zum Beenden: Drücken Sie Strg+C")
    print()

    try:
        # app.py ausführen
        subprocess.call([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\nDashboard wurde beendet.")
