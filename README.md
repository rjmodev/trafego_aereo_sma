# SMA Air Traffic Control - Modular Skeleton with optional visualization

Arquitetura modular do projeto de Controle de Tráfego Aéreo com Sistemas Multiagentes.

Arquivos:
- airspace.py
- agent.py
- atc.py
- conflict_detector.py
- simulation.py
- viz.py (visualização opcional)
- run_demo_viz.py (executa cenários e tenta visualizar)
- tests.py

Como rodar:
1. Entre na pasta do projeto.
2. Rode `python run_demo_viz.py` para executar os cenários. O script tentará usar matplotlib;
   se não estiver instalado, serão salvos CSVs em `outputs/`.
3. Rode `python tests.py` para executar os testes básicos.

Observação: se quiser gráficos, instale matplotlib localmente (`pip install matplotlib`) e
rode `python run_demo_viz.py` novamente. Caso contrário, confira os CSVs em `outputs/`.
