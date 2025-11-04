# 🧸 Sistema de Gerenciamento de Doações de Brinquedos

Este é um sistema de console, desenvolvido em Python, projetado para ajudar pequenas ONGs e instituições de caridade a gerenciar o recebimento e a distribuição de doações de brinquedos.

O projeto utiliza arquivos CSV para persistência de dados, garantindo que o estoque, os usuários e o histórico de transações sejam mantidos entre as sessões.

## ✨ Funcionalidades Principais

* **Controle de Estoque:**
    * Cadastro de novos tipos de produtos (brinquedos) com nome e descrição.
    * O estoque é iniciado em zero e atualizado apenas por transações.
    * Atualização automática de quantidade ao registrar doações (entrada) e retiradas (saída).

* **Sistema de Login Seguro:**
    * **Nível Administrador:** Acesso total, incluindo cadastro de novos produtos, doadores e solicitantes.
    * **Nível Voluntário:** Acesso focado em transações (doação, retirada, ver estoque).
    * Sistema de **cadastro próprio** para voluntários com verificação de nome de usuário.
    * **Recuperação de senha** para voluntários com pergunta de segurança.

* **Gestão de Transações:**
    * Registro de doações (entrada) e retiradas (saída).
    * Seleção de doadores e solicitantes de uma lista cadastrada (com paginação).

* **Auditoria e Relatórios:**
    * O sistema salva automaticamente a **data** e o **nome do usuário** que realizou cada transação.
    * Geração de relatórios de transações (entradas/saídas) e um relatório de estoque atual.

* **Navegação Eficiente:**
    * Todas as listas (produtos, doadores, solicitantes) usam um **sistema de paginação** para facilitar a navegação em grandes volumes de dados.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Bibliotecas Padrão:** `csv`, `os`, `math`, `datetime`
