import sys
import os

# Add directories to python path
ACTION_DIR = os.path.join(os.path.dirname(__file__), '..', 'Action')
BRAIN_DIR = os.path.join(os.path.dirname(__file__), '..', 'Brain')

if ACTION_DIR not in sys.path:
    sys.path.insert(0, ACTION_DIR)
if BRAIN_DIR not in sys.path:
    sys.path.insert(0, BRAIN_DIR)

class KamilaSkills:
    def __init__(self):
        print("🤖 Initializing Kamila Skills (Agent-S Integration)...")
        self.agent = None
        self._init_agent_s()
    
    def _init_agent_s(self):
        """Inicializa o Agent S com pyautogui"""
        try:
            # Importa a integração do Agent S
            from modules.agent_s_integration import AgentS3Integration
            self.agent = AgentS3Integration()
            if self.agent.is_available():
                print("✅ Agent S (pyautogui) inicializado com sucesso!")
            else:
                print("⚠️ Agent S disponível mas não inicializado corretamente")
        except ImportError as e:
            print(f"⚠️ Erro ao importar Agent S: {e}")
            print("   Tentando método alternativo...")
            self.agent = None
        except Exception as e:
            print(f"⚠️ Erro ao inicializar Agent S: {e}")
            self.agent = None

    def perform_action(self, instruction):
        """
        Executa uma ação usando o Agent S.
        
        Args:
            instruction: Instrução em linguagem natural
            
        Returns:
            Resultado da ação executada
        """
        print(f"🤖 [Agent S] Executando: {instruction}")
        
        if self.agent and self.agent.is_available():
            try:
                # Executa a ação via Agent S
                info, actions = self.agent.execute_action(instruction)
                
                if info.get("success"):
                    return f"✅ Ação executada com sucesso! ({info.get('executed')}/{info.get('total')} ações)"
                elif info.get("error"):
                    return f"❌ Erro: {info.get('error')}"
                else:
                    return f"⚠️ Ação parcialmente executada ({info.get('executed')}/{info.get('total')})"
            except Exception as e:
                return f"❌ Erro ao executar ação: {str(e)}"
        else:
            # Fallback: apenas simula a ação
            print(f"⚠️ Agent S não disponível, ação simulada: {instruction}")
            return f"Action simulated: {instruction}"

if __name__ == "__main__":
    # Teste rápido
    skills = KamilaSkills()
    result = skills.perform_action("clique em 100 100")
    print(f"Resultado: {result}")
