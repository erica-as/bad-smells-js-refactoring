// Limites de negócio
const ADMIN_PRIORITY_LIMIT = 1000;
const USER_VISIBLE_MAX = 500;

// Estratégia de formatação: interface comum para CSV e HTML

class CSVReportFormatter {
  header(_user) {
    return 'ID,NOME,VALOR,USUARIO\n';
  }

  formatItem(item, user) {
    return `${item.id},${item.name},${item.value},${user.name}\n`;
  }

  footer(total) {
    return `\nTotal,,\n${total},,`;
  }
}

class HTMLReportFormatter {
  header(user) {
    return [
      '<html><body>',
      '<h1>Relatório</h1>',
      `<h2>Usuário: ${user.name}</h2>`,
      '<table>',
      '<tr><th>ID</th><th>Nome</th><th>Valor</th></tr>',
    ].join('\n') + '\n';
  }

  formatItem(item, _user) {
    const bold = item.priority ? ' style="font-weight:bold;"' : '';
    return `<tr${bold}><td>${item.id}</td><td>${item.name}</td><td>${item.value}</td></tr>\n`;
  }

  footer(total) {
    return `</table>\n<h3>Total: ${total}</h3>\n</body></html>`;
  }
}

// Fábrica de formatadores
function createFormatter(type) {
  const formatters = {
    CSV:  () => new CSVReportFormatter(),
    HTML: () => new HTMLReportFormatter(),
  };
  const factory = formatters[type];
  if (!factory) {
    throw new Error(`Tipo de relatório não suportado: ${type}`);
  }
  return factory();
}

// Verifica se o item deve aparecer para o usuário
function shouldShowItem(item, user) {
  if (user.role === 'ADMIN') return true;
  return user.role === 'USER' && item.value <= USER_VISIBLE_MAX;
}

// Marca itens de alto valor como prioritários para admins
function markPriority(item, user) {
  const result = { ...item };
  if (user.role === 'ADMIN' && result.value > ADMIN_PRIORITY_LIMIT) {
    result.priority = true;
  }
  return result;
}

// Classe principal
export class ReportGenerator {
  constructor(database) {
    this.db = database;
  }

  generateReport(reportType, user, items) {
    const formatter = createFormatter(reportType);
    let output = formatter.header(user);
    let total = 0;

    for (const raw of items) {
      if (!shouldShowItem(raw, user)) continue;

      const processed = markPriority(raw, user);
      output += formatter.formatItem(processed, user);
      total += processed.value;
    }

    output += formatter.footer(total);
    return output.trim();
  }
}
