#!/usr/bin/env python3
"""
Market Context Engine v3.0 - Unified Launcher
Permet de lancer l'API Flask ou l'analyse en ligne de commande
"""

import sys
import argparse
from pathlib import Path

# Ajout du répertoire core au path pour les imports
current_dir = Path(__file__).parent
core_dir = current_dir / "core"

# Vérification que le dossier core existe
if not core_dir.exists():
    print(f"\n❌ Erreur: Le dossier 'core' n'existe pas dans {current_dir}")
    print("Structure attendue:")
    print("  analyse/")
    print("  ├── run.py")
    print("  ├── requirements.txt")
    print("  └── core/")
    print("      ├── api.py")
    print("      ├── volatility_system.py")
    print("      └── context_memory.py")
    print("      └── decision_engine.py")
    print("      └── execution_engine.py")
    sys.exit(1)

# Ajout du dossier core au path
sys.path.insert(0, str(core_dir))


def run_api(port=5004, debug=True):
    """Lance l'API Flask avec l'interface web"""
    print("\n" + "=" * 70)
    print("🚀 Launching Market Context Engine API")
    print("=" * 70)
    
    try:
        from api import app
        print(f"\n🌐 Starting Flask server on port {port}")
        print(f"📊 Open http://localhost:{port} in your browser")
        print("\n💡 Press CTRL+C to stop the server\n")
        
        app.run(debug=debug, host='0.0.0.0', port=port)
        
    except ImportError as e:
        print(f"\n❌ Error importing API module: {e}")
        print(f"\nVérifiez que ces fichiers existent dans {core_dir}:")
        print("  - api.py")
        print("  - volatility_system.py")
        print("  - context_memory.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error starting API: {e}")
        sys.exit(1)


def run_cli(ticker="SPY", lookback=504, account_size=100000, risk_per_trade=0.01):
    """Lance l'analyse en ligne de commande"""
    print("\n" + "=" * 70)
    print("🚀 Launching Market Context Engine CLI")
    print("=" * 70)
    
    try:
        from volatility_system import MarketContextEngine
        
        print(f"\n⚙️  Configuration:")
        print(f"   - Ticker: {ticker}")
        print(f"   - Lookback: {lookback} days")
        print(f"   - Account: ${account_size:,.0f}")
        print(f"   - Risk/Trade: {risk_per_trade*100}%")
        print()
        
        # Initialisation et exécution
        engine = MarketContextEngine(
            ticker=ticker,
            lookback_days=lookback,
            account_size=account_size,
            risk_per_trade=risk_per_trade
        )
        
        engine.run()
        
        print("\n✅ Analysis completed successfully")
        
    except ImportError as e:
        print(f"\n❌ Error importing volatility_system module: {e}")
        print(f"\nVérifiez que ces fichiers existent dans {core_dir}:")
        print("  - volatility_system.py")
        print("  - context_memory.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main():
    """Point d'entrée principal avec parsing des arguments"""
    parser = argparse.ArgumentParser(
        description="Market Context Engine v3.0 - Professional Risk Intelligence System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Lancer l'interface web (recommandé)
  python run.py --api
  
  # Lancer l'interface web sur un port spécifique
  python run.py --api --port 8080
  
  # Analyse CLI pour SPY
  python run.py --cli
  
  # Analyse CLI pour un autre ticker
  python run.py --cli --ticker AAPL
  
  # Analyse CLI avec configuration personnalisée
  python run.py --cli --ticker TSLA --account 50000 --risk 0.02
  
  # Mode interactif (défaut si aucun argument)
  python run.py

Structure des fichiers:
  analyse/
  ├── run.py          (ce fichier)
  └── core/
      ├── api.py
      ├── volatility_system.py
      └── context_memory.py
        """
    )
    
    # Arguments principaux
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        '--api',
        action='store_true',
        help='Lance l\'API Flask avec interface web'
    )
    mode_group.add_argument(
        '--cli',
        action='store_true',
        help='Lance l\'analyse en ligne de commande'
    )
    
    # Options pour l'API
    parser.add_argument(
        '--port',
        type=int,
        default=5004,
        help='Port pour l\'API Flask (défaut: 5004)'
    )
    parser.add_argument(
        '--no-debug',
        action='store_true',
        help='Désactive le mode debug Flask'
    )
    
    # Options pour le CLI
    parser.add_argument(
        '--ticker',
        type=str,
        default='SPY',
        help='Ticker à analyser (défaut: SPY)'
    )
    parser.add_argument(
        '--lookback',
        type=int,
        default=504,
        help='Nombre de jours d\'historique (défaut: 504)'
    )
    parser.add_argument(
        '--account',
        type=float,
        default=100000,
        help='Taille du compte (défaut: 100000)'
    )
    parser.add_argument(
        '--risk',
        type=float,
        default=0.01,
        help='Risque par trade en décimal (défaut: 0.01 = 1%%)'
    )
    
    args = parser.parse_args()
    
    # Si aucun mode spécifié, mode interactif
    if not args.api and not args.cli:
        print("\n" + "=" * 70)
        print("🎯 MARKET CONTEXT ENGINE v3.0")
        print("=" * 70)
        print("\nChoisissez un mode de lancement:")
        print("\n  1. API Web Interface (recommandé)")
        print("  2. CLI Analysis")
        print("  3. Quitter")
        
        while True:
            choice = input("\nVotre choix (1-3): ").strip()
            
            if choice == '1':
                run_api(port=args.port, debug=not args.no_debug)
                break
            elif choice == '2':
                ticker = input(f"Ticker [{args.ticker}]: ").strip().upper() or args.ticker
                run_cli(
                    ticker=ticker,
                    lookback=args.lookback,
                    account_size=args.account,
                    risk_per_trade=args.risk
                )
                break
            elif choice == '3':
                print("\n👋 Au revoir!\n")
                sys.exit(0)
            else:
                print("❌ Choix invalide, veuillez entrer 1, 2 ou 3")
    
    # Mode API
    elif args.api:
        run_api(port=args.port, debug=not args.no_debug)
    
    # Mode CLI
    elif args.cli:
        run_cli(
            ticker=args.ticker.upper(),
            lookback=args.lookback,
            account_size=args.account,
            risk_per_trade=args.risk
        )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Arrêt demandé par l'utilisateur\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erreur fatale: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)