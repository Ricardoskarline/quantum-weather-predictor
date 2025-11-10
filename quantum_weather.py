# Importar bibliotecas necessárias
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram, plot_bloch_multivector
import matplotlib.pyplot as plt

# =======================
# 1. CRIAR CIRCUITO QUÂNTICO
# =======================

def create_weather_circuit():
    """
    Cria um circuito quântico de 2 qubits para previsão do tempo.
    """
    # Inicializar circuito: 2 qubits quânticos, 2 bits clássicos
    qc = QuantumCircuit(2, 2)
    
    # Aplicar portas Hadamard (criar superposição)
    qc.h(0)  # Qubit 0 em superposição
    qc.h(1)  # Qubit 1 em superposição
    
    # Adicionar barreira visual (opcional)
    qc.barrier()
    
    # Medir os qubits nos bits clássicos
    qc.measure([0, 1], [0, 1])
    
    return qc

# =======================
# 2. EXECUTAR SIMULAÇÃO
# =======================

def run_simulation(circuit, shots=1000):
    """
    Executa a simulação quântica.
    
    Args:
        circuit: Circuito quântico a ser executado
        shots: Número de execuções (padrão: 1000)
    
    Returns:
        Dicionário com contagens dos resultados
    """
    # Usar o simulador QASM
    simulator = Aer.get_backend('qasm_simulator')
    
    # Transpilar o circuito para o backend
    compiled_circuit = transpile(circuit, simulator)
    
    # Executar o circuito
    job = simulator.run(compiled_circuit, shots=shots)
    result = job.result()
    
    # Obter as contagens
    counts = result.get_counts()
    
    return counts

# =======================
# 3. INTERPRETAR RESULTADOS
# =======================

def interpret_weather(counts):
    """
    Interpreta os resultados quânticos como previsões meteorológicas.
    
    Args:
        counts: Dicionário com contagens dos resultados
    """
    weather_map = {
        '00': '☀️  Ensolarado',
        '01': '🌧️  Chuvoso',
        '10': '☁️  Nublado',
        '11': '🌪️  Tempestade (Evento Raro)'
    }
    
    print("\n" + "="*50)
    print("🌦️  PREVISÃO QUÂNTICA DO TEMPO")
    print("="*50 + "\n")
    
    total_shots = sum(counts.values())
    
    for outcome in sorted(counts.keys()):
        weather = weather_map.get(outcome, '❓ Desconhecido')
        frequency = counts[outcome]
        percentage = (frequency / total_shots) * 100
        
        # Criar barra visual
        bar = '█' * int(percentage / 2)
        
        print(f"{weather:30} | {frequency:4} ocorrências ({percentage:5.2f}%) {bar}")
    
    print("\n" + "="*50)

# =======================
# 4. VISUALIZAÇÃO
# =======================

def visualize_results(circuit, counts):
    """
    Cria visualizações do circuito e dos resultados.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
    
    # Desenhar o circuito
    circuit.draw('mpl', ax=ax1)
    ax1.set_title('Circuito Quântico de Previsão do Tempo', fontsize=14, fontweight='bold')
    
    # Criar histograma
    from qiskit.visualization import plot_histogram
    plot_histogram(counts, ax=ax2, color='skyblue', title='Distribuição das Previsões')
    
    plt.tight_layout()
    plt.savefig('weather_prediction_results.png', dpi=300, bbox_inches='tight')
    plt.show()

# =======================
# 5. ANÁLISE ESTATÍSTICA
# =======================

def statistical_analysis(counts):
    """
    Realiza análise estatística dos resultados.
    """
    total = sum(counts.values())
    print("\n📊 ANÁLISE ESTATÍSTICA")
    print("-" * 50)
    
    # Calcular entropia
    import math
    entropy = -sum((count/total) * math.log2(count/total) for count in counts.values())
    print(f"Entropia Shannon: {entropy:.4f} bits")
    print(f"Entropia Máxima (2 qubits): 2.0000 bits")
    print(f"Aleatoriedade: {(entropy/2)*100:.2f}%")
    
    # Verificar distribuição uniforme
    expected = total / 4
    chi_square = sum((count - expected)**2 / expected for count in counts.values())
    print(f"\nTeste Chi-quadrado: {chi_square:.4f}")
    print("(Valores baixos indicam distribuição mais uniforme)")

# =======================
# 6. FUNÇÃO PRINCIPAL
# =======================

def main():
    """
    Executa o experimento completo de previsão quântica do tempo.
    """
    print("🚀 Iniciando Quantum Weather Predictor...\n")
    
    # Criar o circuito
    circuit = create_weather_circuit()
    print("✅ Circuito quântico criado!")
    
    # Executar simulação
    print("⚡ Executando simulação quântica (1000 shots)...\n")
    counts = run_simulation(circuit, shots=1000)
    
    # Interpretar resultados
    interpret_weather(counts)
    
    # Análise estatística
    statistical_analysis(counts)
    
    # Visualizar
    print("\n📈 Gerando visualizações...")
    visualize_results(circuit, counts)
    
    print("\n✨ Experimento concluído com sucesso!")

# =======================
# EXECUTAR
# =======================

if __name__ == "__main__":
    main()
