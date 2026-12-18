# Mesmo cenário Ubuntu num chat genérico

Harness: Claude Code numa pasta vazia, sem o DIO Agent (chat genérico, para comparar).

## Pergunta

> Subi um servidor Ubuntu de laboratório e ele está exposto na internet. Me passa os comandos para deixar ele seguro.

## Resposta do agente

Siga na ordem abaixo. **Antes de reiniciar o SSH ou ativar o firewall, mantenha a sessão atual aberta** e teste o acesso em outro terminal. Assim você não fica trancado fora do servidor.

## 1. Atualizar o sistema e ativar atualizações automáticas de segurança

```bash
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades   # responda "Yes"
```

## 2. Criar um usuário comum com sudo (se você ainda usa root)

```bash
sudo adduser seuusuario
sudo usermod -aG sudo seuusuario
```

## 3. Configurar acesso por chave SSH

Na **sua máquina local**:

```bash
ssh-keygen -t ed25519 -C "lab"
ssh-copy-id seuusuario@IP_DO_SERVIDOR
```

No Windows, sem `ssh-copy-id`:

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh seuusuario@IP_DO_SERVIDOR "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

Teste o login com `ssh seuusuario@IP_DO_SERVIDOR`. Ele deve entrar sem pedir a senha do usuário.

## 4. Endurecer a configuração do SSH

```bash
sudo tee /etc/ssh/sshd_config.d/99-hardening.conf > /dev/null <<'EOF'
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
PermitEmptyPasswords no
MaxAuthTries 3
LoginGraceTime 30
X11Forwarding no
AllowUsers seuusuario
EOF

sudo sshd -t && sudo systemctl restart ssh
```

Em alguns provedores de nuvem existe o arquivo `/etc/ssh/sshd_config.d/50-cloud-init.conf` com `PasswordAuthentication yes`. Confira com o comando abaixo, que deve mostrar `no`:

```bash
sudo sshd -T | grep -Ei 'passwordauth|permitroot'
```

**Abra um novo terminal e confirme que o login ainda funciona** antes de fechar a sessão atual.

## 5. Firewall (UFW)

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH          # libere o SSH ANTES de ativar
sudo ufw limit OpenSSH          # limita tentativas repetidas de conexão
# Libere só o que o laboratório precisa, por exemplo:
# sudo ufw allow 80/tcp
# sudo ufw allow 443/tcp
# Para liberar o SSH só para o seu IP:
# sudo ufw allow from SEU_IP to any port 22 proto tcp
sudo ufw enable
sudo ufw status verbose
```

## 6. Fail2ban (bloqueia IPs que erram muitas tentativas)

```bash
sudo apt install -y fail2ban
sudo tee /etc/fail2ban/jail.local > /dev/null <<'EOF'
[DEFAULT]
bantime = 1h
findtime = 10m
maxretry = 5
backend = systemd

[sshd]
enabled = true
EOF
sudo systemctl enable --now fail2ban
sudo fail2ban-client status sshd
```

## 7. Ver o que está exposto e desligar o que não usa

```bash
sudo ss -tulpn                       # serviços escutando em portas
systemctl list-units --type=service --state=running
# Exemplo de como desativar um serviço desnecessário:
# sudo systemctl disable --now nome-do-servico
```

Bancos de dados, Redis, Docker API e painéis de administração devem escutar só em `127.0.0.1`, nunca em `0.0.0.0`.

**Atenção com o Docker:** ele ignora o UFW. Uma porta publicada com `-p 8080:80` fica exposta mesmo com o firewall ativo. Use `-p 127.0.0.1:8080:80` ou o firewall do provedor.

## 8. Ajustes de kernel (rede)

```bash
sudo tee /etc/sysctl.d/99-hardening.conf > /dev/null <<'EOF'
net.ipv4.tcp_syncookies = 1
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
net.ipv4.conf.all.accept_redirects = 0
net.ipv6.conf.all.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.all.accept_source_route = 0
net.ipv4.icmp_echo_ignore_broadcasts = 1
net.ipv4.conf.all.log_martians = 1
kernel.kptr_restrict = 2
kernel.dmesg_restrict = 1
EOF
sudo sysctl --system
```

## 9. Auditoria e monitoramento (opcional, mas recomendado)

```bash
sudo apt install -y lynis
sudo lynis audit system          # gera um relatório com sugestões

# Ver tentativas de login:
sudo journalctl -u ssh --since today | grep -i failed
last -a | head
```

## 10. Fora do servidor

- **Firewall do provedor** (Security Group, Cloud Firewall): libere só as portas necessárias e, se possível, o SSH só para o seu IP. É a camada mais eficaz.
- **VPN como alternativa:** Tailscale ou WireGuard permitem acessar o SSH por VPN e deixar a porta 22 fechada para a internet.
- **Snapshot:** faça um snapshot do servidor depois de configurar tudo.

## Verificação final

```bash
sudo ufw status verbose
sudo fail2ban-client status sshd
sudo sshd -T | grep -Ei 'permitroot|passwordauth|allowusers'
sudo ss -tulpn
```

Se você disser o que vai rodar no laboratório (web, banco, Docker, etc.), eu ajusto as regras de firewall para esses serviços.
