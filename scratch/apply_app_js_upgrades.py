import os

JS_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\app.js"

def main():
    print(f"Lendo {JS_PATH} para aplicar atualizações...")
    with open(JS_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update localStorage merge-on-load upgrade block
    old_storage_block = """// Carregar estado persistido do localStorage se existir, senão usar semente inicial
if (localStorage.getItem('moderation_dataset')) {
  try {
    let localDataset = JSON.parse(localStorage.getItem('moderation_dataset'));
    // Merge inteligente: adiciona termos da semente estática que não existem no localDataset
    let localTerms = new Set(localDataset.map(item => item.termo.toLowerCase().trim()));
    let addedCount = 0;
    
    staticSeedDataset.forEach(seedItem => {
      let seedTerm = seedItem.termo.toLowerCase().trim();
      if (!localTerms.has(seedTerm)) {
        localDataset.push(seedItem);
        localTerms.add(seedTerm);
        addedCount++;
      }
    });
    
    dataset = localDataset;
    
    if (addedCount > 0) {
      console.log(`Auto-upgrade: Mesclados ${addedCount} novos termos da semente estática para o LocalStorage.`);
      localStorage.setItem('moderation_dataset', JSON.stringify(dataset));
    }
  } catch (e) {
    console.error("Erro ao carregar dados do LocalStorage, restaurando padrão.", e);
  }
} else {"""

    new_storage_block = """// Carregar estado persistido do localStorage se existir, senão usar semente inicial
if (localStorage.getItem('moderation_dataset')) {
  try {
    let localDataset = JSON.parse(localStorage.getItem('moderation_dataset'));
    
    // Mapeia semente estática para busca rápida
    let seedMap = new Map();
    staticSeedDataset.forEach(item => {
      seedMap.set(item.termo.toLowerCase().trim(), item);
    });
    
    let upgradedCount = 0;
    
    // Auto-upgrade: atualiza as categorias e metadados dos termos no LocalStorage usando a semente atualizada
    localDataset.forEach(item => {
      let termKey = item.termo.toLowerCase().trim();
      if (seedMap.has(termKey)) {
        let seedItem = seedMap.get(termKey);
        // Se a categoria mudou (por exemplo, ganhou o prefixo PT-BR / PT-PT), atualiza
        if (item.categoria !== seedItem.categoria) {
          item.categoria = seedItem.categoria;
          upgradedCount++;
        }
      }
    });

    // Merge inteligente: adiciona termos da semente estática que não existem no localDataset
    let localTerms = new Set(localDataset.map(item => item.termo.toLowerCase().trim()));
    let addedCount = 0;
    
    staticSeedDataset.forEach(seedItem => {
      let seedTerm = seedItem.termo.toLowerCase().trim();
      if (!localTerms.has(seedTerm)) {
        localDataset.push(seedItem);
        localTerms.add(seedTerm);
        addedCount++;
      }
    });
    
    dataset = localDataset;
    
    if (addedCount > 0 || upgradedCount > 0) {
      console.log(`Auto-upgrade: Atualizados ${upgradedCount} termos e adicionados ${addedCount} novos termos da semente estática.`);
      localStorage.setItem('moderation_dataset', JSON.stringify(dataset));
    }
  } catch (e) {
    console.error("Erro ao carregar dados do LocalStorage, restaurando padrão.", e);
  }
} else {"""

    if old_storage_block in content:
        content = content.replace(old_storage_block, new_storage_block)
        print("   Sucesso: Bloco localStorage atualizado.")
    else:
        print("   Erro/Aviso: Bloco localStorage original não encontrado como string literal! Verificando se já foi atualizado ou tentando alternativa...")
        # Check if already has upgradedCount
        if "upgradedCount" in content:
            print("   LocalStorage já parece ter sido atualizado.")
        else:
            # Let's do a fallback replace if needed
            print("   Tentando busca flexível para o bloco de localStorage...")
            import re
            pattern = r"// Carregar estado persistido do localStorage.*?dataset = localDataset;.*?localStorage\.setItem\('moderation_dataset', JSON\.stringify\(dataset\)\);\s*\}\s*\} catch \(e\) \{.*?\}\s*\} else \{"
            content, count = re.subn(pattern, new_storage_block, content, flags=re.DOTALL)
            if count > 0:
                print(f"   Sucesso (fallback regex): Bloco localStorage atualizado em {count} ocorrências.")
            else:
                print("   Falha crítica: Bloco localStorage não pôde ser substituído.")
                return

    # 2. Update renderTable()'s filtering logic
    # Find the filter data block inside renderTable()
    old_filter_block = """  const filteredData = dataset.filter((item, index) => {
    const matchesSearch = item.termo.toLowerCase().includes(searchQuery) || 
                          item.explicacao.toLowerCase().includes(searchQuery) ||
                          item.alternativa.toLowerCase().includes(searchQuery);
    
    const matchesSeverity = severityFilter === '' || item.severidade === severityFilter;
    const matchesCategory = categoryFilter === '' || item.categoria === categoryFilter;

    let matchesLanguage = true;
    if (languageFilter === 'pt-br') {
      matchesLanguage = !item.categoria.startsWith('Internacional - ');
    } else if (languageFilter !== '') {
      matchesLanguage = item.categoria === languagePrefixes[languageFilter];
    }

    // Preserva o índice original do item para manipulação direta
    item._originalIndex = index;

    return matchesSearch && matchesSeverity && matchesCategory && matchesLanguage;
  });"""

    new_filter_block = """  const filteredData = dataset.filter((item, index) => {
    const matchesSearch = item.termo.toLowerCase().includes(searchQuery) || 
                          item.explicacao.toLowerCase().includes(searchQuery) ||
                          item.alternativa.toLowerCase().includes(searchQuery);
    
    const matchesSeverity = severityFilter === '' || item.severidade === severityFilter;
    
    // Tratamento de Categorias de forma agnóstica de prefixo regional para PT-BR/PT-PT
    let cleanCategory = item.categoria;
    if (cleanCategory.startsWith('PT-BR - ')) {
      cleanCategory = cleanCategory.substring(8);
    } else if (cleanCategory.startsWith('PT-PT - ')) {
      cleanCategory = cleanCategory.substring(8);
    } else if (cleanCategory.startsWith('PT-BR/PT-PT - ')) {
      cleanCategory = cleanCategory.substring(14);
    }
    const matchesCategory = categoryFilter === '' || cleanCategory === categoryFilter;

    // Tratamento e separação avançada de idiomas (PT-BR, PT-PT e Internacional)
    let matchesLanguage = true;
    if (languageFilter === 'pt-br') {
      // PT-BR engloba termos específicos do Brasil e termos comuns, além de qualquer termo customizado local (sem prefixo de internacional)
      matchesLanguage = !item.categoria.startsWith('Internacional - ') && !item.categoria.startsWith('PT-PT - ');
    } else if (languageFilter === 'pt-pt') {
      // PT-PT engloba termos específicos de Portugal e termos comuns
      matchesLanguage = item.categoria.startsWith('PT-PT - ') || item.categoria.startsWith('PT-BR/PT-PT - ');
    } else if (languageFilter !== '') {
      // Idiomas internacionais usam mapeamento direto de categoria
      matchesLanguage = item.categoria === languagePrefixes[languageFilter];
    }

    // Preserva o índice original do item para manipulação direta
    item._originalIndex = index;

    return matchesSearch && matchesSeverity && matchesCategory && matchesLanguage;
  });"""

    if old_filter_block in content:
        content = content.replace(old_filter_block, new_filter_block)
        print("   Sucesso: Bloco de filtragem de renderTable atualizado.")
    else:
        print("   Erro/Aviso: Bloco de filtragem de renderTable não encontrado como string literal! Verificando se já foi atualizado ou tentando alternativa...")
        if "cleanCategory.startsWith('PT-BR - ')" in content:
            print("   Bloco de filtragem de renderTable já parece ter sido atualizado.")
        else:
            # Let's do a fallback match using regex
            print("   Tentando busca flexível para o bloco de filtragem de renderTable...")
            import re
            pattern = r"const filteredData = dataset\.filter\(\(item, index\) => \{.*?return matchesSearch && matchesSeverity && matchesCategory && matchesLanguage;\s*\}\);"
            content, count = re.subn(pattern, new_filter_block, content, flags=re.DOTALL)
            if count > 0:
                print(f"   Sucesso (fallback regex): Bloco de filtragem de renderTable atualizado em {count} ocorrências.")
            else:
                print("   Falha crítica: Bloco de filtragem de renderTable não pôde ser substituído.")
                return

    # 3. Save modifications
    print("3. Gravando alterações de volta em app.js...")
    with open(JS_PATH, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Pronto! Atualizações aplicadas no app.js com sucesso!")

if __name__ == "__main__":
    main()
