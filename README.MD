# 🛡️ Simulação de Malware com Python — Ransomware e Keylogger

Projeto educacional desenvolvido para fins de aprendizado em cibersegurança, utilizando Python para simular o comportamento básico de Ransomware e Keylogger em ambiente controlado.

O objetivo deste laboratório é compreender como determinadas ameaças digitais funcionam, como podem afetar sistemas e usuários, além de estudar medidas de prevenção, detecção e mitigação utilizadas no mundo real.

---

# 📚 Objetivos do Projeto

- Compreender o funcionamento básico de um Ransomware;
- Entender conceitos de criptografia de arquivos;
- Simular captura de eventos de teclado;
- Explorar técnicas de detecção e defesa contra malware;
- Documentar processos técnicos e evidências;
- Utilizar o GitHub como portfólio técnico.

---

# ⚠️ Aviso Ético

> Todos os testes foram realizados exclusivamente em ambiente controlado e autorizado para fins educacionais.

Este projeto NÃO deve ser utilizado em sistemas reais, ambientes de terceiros ou qualquer situação não autorizada.

---

# 🖥️ Ambiente Utilizado

| Componente | Descrição |
|---|---|
| Sistema Operacional | Windows 11 |
| Linguagem | Python 3 |
| IDE | VSCode |
| Ambiente Virtual | venv |
| Bibliotecas | cryptography, pynput |

---

# 🧰 Tecnologias Utilizadas

- Python
- Fernet (Cryptography)
- OS Module
- pynput
- VSCode
- GitHub

---

# 📂 Estrutura do Projeto

```txt
python-malware-lab/
│
├── ransomware/
│   ├── ransomware.py
│   ├── secret.key
│   └── test_files/
│
├── keylogger/
│   ├── keylogger.py
│   └── logs.txt
│
├── images/
│
├── README.md
│
└── mitigation/
    └── defense_notes.md