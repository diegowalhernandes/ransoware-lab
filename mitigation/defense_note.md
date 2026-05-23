# 🛡️ Defense Notes — Prevenção e Mitigação de Malware

Este documento reúne observações, práticas de segurança e estratégias de mitigação estudadas durante o desenvolvimento do laboratório educacional de simulação de malware em Python.

O objetivo é compreender como ameaças como Ransomware e Keyloggers podem impactar sistemas e usuários, além de identificar mecanismos modernos de proteção utilizados na área de cibersegurança.

---

# 🔐 Proteção Contra Ransomware

## ✅ Backups Frequentes

Uma das medidas mais importantes contra ransomware é manter backups atualizados.

### Recomendações:
- utilizar backups offline;
- manter múltiplas versões;
- testar restauração periodicamente;
- separar backup da rede principal.

---

## ✅ Antivírus e EDR

Soluções modernas conseguem detectar:

- criptografia em massa;
- comportamento suspeito;
- alteração simultânea de arquivos;
- geração de chaves criptográficas.

### Exemplos:
- Microsoft Defender;
- CrowdStrike;
- SentinelOne;
- Sophos;
- Bitdefender.

---

## ✅ Atualizações de Segurança

Sistemas desatualizados frequentemente possuem vulnerabilidades exploráveis.

### Importância:
- corrigir falhas conhecidas;
- reduzir superfície de ataque;
- impedir exploração automatizada.

---

## ✅ Controle de Privilégios

Princípio do menor privilégio:

- usuários não devem possuir permissões administrativas desnecessárias;
- segmentação reduz impacto do malware.

---

## ✅ Segmentação de Rede

A segmentação limita movimentação lateral.

### Benefícios:
- reduz propagação;
- protege servidores críticos;
- isola dispositivos vulneráveis.

---

## ✅ MFA (Autenticação Multifator)

Mesmo com credenciais comprometidas, o MFA dificulta acesso indevido.

---

## ✅ Bloqueio de Macros

Muitos ataques iniciam via documentos maliciosos.

### Medidas:
- desabilitar macros;
- restringir execução automática;
- utilizar Protected View.

---

# ⌨️ Proteção Contra Keyloggers

## ✅ Monitoramento Comportamental

Ferramentas modernas detectam:

- captura de eventos de teclado;
- acesso suspeito ao sistema;
- gravação persistente de entradas.

---

## ✅ Firewalls

Firewalls ajudam a:

- bloquear conexões suspeitas;
- impedir exfiltração de dados;
- monitorar tráfego anômalo.

---

## ✅ Educação do Usuário

A conscientização é uma das defesas mais importantes.

### Principais riscos:
- phishing;
- downloads maliciosos;
- anexos desconhecidos;
- engenharia social.

---

## ✅ Monitoramento de Processos

Ferramentas de monitoramento podem identificar:
- processos desconhecidos;
- scripts suspeitos;
- comportamento anômalo.

---

# 🧪 Observações do Laboratório

Durante os testes, o Windows Defender identificou comportamento semelhante a ransomware devido a:

- criptografia de arquivos;
- modificação de múltiplos arquivos;
- uso de chaves criptográficas;
- comportamento heurístico suspeito.

Isso demonstra a eficiência de mecanismos modernos de detecção comportamental.

---

# 🔍 Importância do Sandboxing

Ambientes isolados permitem:
- análise segura;
- execução controlada;
- observação de comportamento malicioso;
- redução de riscos ao sistema principal.

### Exemplos:
- máquinas virtuais;
- containers;
- sandboxes automatizadas.

---

# 🚨 Indicadores de Comprometimento (IOCs)

Exemplos de sinais suspeitos:

- arquivos renomeados;
- extensão `.encrypted`;
- aumento repentino de uso de disco;
- processos desconhecidos;
- conexões externas incomuns;
- alteração massiva de arquivos.

---

# 📚 Lições Aprendidas

Este laboratório permitiu compreender:

- funcionamento básico de ransomware;
- importância de backups;
- conceitos de criptografia;
- captura de eventos de entrada;
- atuação de antivírus modernos;
- importância de políticas de segurança.

---

# ⚠️ Aviso Ético

Todos os experimentos foram realizados em ambiente controlado e exclusivamente para fins educacionais e de aprendizado em cibersegurança.