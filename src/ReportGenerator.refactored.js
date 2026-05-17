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

// Classe principal
export class ReportGenerator {
  constructor(database) {
    this.db = database;
  }

  generateReport(reportType, user, items) {
    const formatter = createFormatter(reportType);
    let output = formatter.header(user);
    let total = 0;

    for (const item of items) {
      if (user.role === 'ADMIN') {
        if (item.value > ADMIN_PRIORITY_LIMIT) {
          item.priority = true;
        }
        output += formatter.formatItem(item, user);
        total += item.value;
      } else if (user.role === 'USER') {
        if (item.value <= USER_VISIBLE_MAX) {
          output += formatter.formatItem(item, user);
          total += item.value;
        }
      }
    }

    output += formatter.footer(total);
    return output.trim();
  }
}
