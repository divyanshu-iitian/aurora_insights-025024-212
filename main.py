# main.py

from core.engine import Engine

def main():
    engine = Engine()
    try:
        engine.initialize()
        engine.run()
    except Exception as e:
        print(f"Error: {e}")
        exit(1)

if __name__ == "__main__":
    main()

# core/engine.py

class Engine:
    def initialize(self):
        self.modules = [
            DataIngestion(),
            DataProcessing(),
            DataVisualization(),
            PredictiveAnalytics(),
            BusinessIntelligence()
        ]

    def run(self):
        for module in self.modules:
            try:
                module.execute()
            except Exception as e:
                print(f"Error running {module.__class__.__name__}: {e}")