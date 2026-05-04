# Projeto: Luz no Caminho - Gestão de Acessibilidade Urbana
# Tecnologia: Python com Flask (Simulação de API)

from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Simulação de Banco de Dados de Postes
postes_db = {
    "P001": {"localizacao": "Rua das Flores, 10", "status": "OK", "intensidade": "50%"},
    "P002": {"localizacao": "Av. Central, 500", "status": "Manutenção", "intensidade": "0%"},
}

@app.route('/alerta-pcd', methods=['POST'])
def alerta_pcd():
    """
    Rota acionada pelo App do Cidadão ou PcD.
    Aumenta a luz do poste mais próximo para 100%.
    """
    dados = request.json
    id_poste = dados.get("id_poste")
    
    if id_poste in postes_db:
        postes_db[id_poste]["intensidade"] = "100%"
        print(f"LOG [{datetime.datetime.now()}]: Intensidade do poste {id_poste} aumentada para Acessibilidade.")
        return jsonify({"status": "Sucesso", "mensagem": "Luz intensificada no seu trajeto!"}), 200
    
    return jsonify({"status": "Erro", "mensagem": "Poste não encontrado."}), 404

@app.route('/monitoramento', methods=['GET'])
def listar_postes():
    return jsonify(postes_db)

if __name__ == '__main__':
    # O servidor rodará localmente na porta 5000
    app.run(debug=True)