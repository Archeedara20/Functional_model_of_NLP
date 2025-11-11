def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print("          🎙️  VIRTUAL ASSISTANT - VOICE ENABLED")
    print("     Based on Functional Models of NLP")
    print("="*70 + "\n")


def print_analysis(result):
    """Pretty print analysis results"""
    print("\n" + "-"*70)
    print(f"📊 ANALYSIS:")
    print(f"  • Speech Act: {result['analysis']['speech_act'].upper()}")
    print(f"  • Intent: {result['analysis']['intent']}")
    print(f"  • Confidence: {result['analysis']['confidence']:.2f}")
    print(f"  • Polite: {'Yes' if result['analysis']['is_polite'] else 'No'}")
    
    roles = result['analysis']['semantic_roles']
    if any(roles.values()):
        print(f"\n🎭 SEMANTIC ROLES:")
        for role, value in roles.items():
            if value:
                print(f"  • {role.capitalize()}: {value}")
    
    if result['analysis']['entities']:
        print(f"\n🏷️  ENTITIES:")
        for entity, value in result['analysis']['entities'].items():
            print(f"  • {entity.capitalize()}: {value}")
    
    print("-"*70 + "\n")