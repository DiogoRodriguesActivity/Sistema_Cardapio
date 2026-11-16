Defina o requisito e as regras: o que pode criar/consultar/editar/excluir, quem pode fazer cada ação, quais campos são obrigatórios e quais restrições existem. Ex.: cliente só acessa seu próprio perfil; CPF/e-mail únicos; até 3 rendimentos.
Banco Supabase: crie/altere a tabela e as constraints no schema.sql (PK, FK, NOT NULL, UNIQUE, checks). Não coloque credenciais no código.
Model JPA: crie uma classe em model/ com @Entity, @Table, campos e relacionamentos correspondentes ao banco.
Repository: crie uma interface em repository/ estendendo JpaRepository<Entidade, Long> e adicione apenas consultas específicas necessárias.
DTOs: separe entrada e saída, sem expor entidade JPA diretamente. Use Jakarta Validation (@NotBlank, @Email, etc.) para validar payloads.
Service: implemente regras de negócio e persistência com @Transactional. Retorne 404 quando não existir, 409 para conflito e 403 quando não houver autorização.
Controller REST: exponha as rotas CRUD, valide requests com @Valid e use os status HTTP apropriados: 201 criação, 200 leitura/alteração, 204 exclusão.
Segurança: ajuste os matchers por método e papel em SecurityConfig.java. Mantenha tudo privado por padrão; além do papel, confira no controller/service se o recurso pertence ao usuário autenticado. authenticated() sozinho não garante que o cliente só acesse os próprios dados.
Front-end: crie formulário/listagem, consuma a API com api.js, envie o JWT automaticamente e mostre estados de carregamento, sucesso e erro. Esconda ações que o papel não pode executar, mas nunca dependa apenas disso para segurança.
Teste e documentação: valide criação, leitura, atualização, exclusão, entradas inválidas, recurso inexistente e tentativa de acessar recurso de outro usuário. Atualize README/schema/modelos UML e rode lint/build/testes.
