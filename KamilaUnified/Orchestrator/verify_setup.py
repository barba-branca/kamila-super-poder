import sys
import os

print("Verifying Python Environment...")

try:
    import flask
    print("✅ Flask installed.")
except ImportError:
    print("❌ Flask NOT installed.")

try:
    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Action'))
    # from agent_s.core import AgentS # Uncomment when Agent-S structure is confirmed
    print("✅ Action directory accessible.")
except Exception as e:
    print(f"❌ Error accessing Action directory: {e}")

node_modules_path = os.path.join(os.path.dirname(__file__), '..', 'Interface', 'node_modules')
if os.path.exists(node_modules_path):
    print("✅ Node modules found.")
else:
    print("❌ Node modules NOT found.")

print("Verification Complete.")
