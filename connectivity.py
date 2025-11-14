import subprocess
import time
from datetime import datetime


def testar_conectividade(host, port, timeout=3):
    inicio = time.time()
    comando = ['nc', '-zv', '-w', str(timeout), host, str(port)]
    
    try:
        resultado = subprocess.run(comando, capture_output=True, text=True, timeout=timeout)
        tempo_resposta = round(time.time() - inicio, 3)
        
        sucesso = resultado.returncode == 0
        mensagem = resultado.stderr.strip() or resultado.stdout.strip()

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "host": host,
            "port": port,
            "status": "sucesso" if sucesso else "falha",
            "mensagem": mensagem,
            "tempo_resposta_seg": tempo_resposta,
            "retorno_nc": resultado.returncode
        }

    except subprocess.TimeoutExpired:
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "host": host,
            "port": port,
            "status": "timeout",
            "mensagem": f"Timeout após {timeout}s",
            "tempo_resposta_seg": timeout,
            "retorno_nc": -1
        }
