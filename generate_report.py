#!/usr/bin/env python3
"""Gera o relatório final em PDF para o projeto de Bad Smells."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, HRFlowable
)
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from datetime import datetime

OUTPUT = "relatorio-final.pdf"

def build():
    doc = SimpleDocTemplate(OUTPUT, pagesize=letter,
                            topMargin=0.65*inch, bottomMargin=0.65*inch,
                            leftMargin=0.75*inch, rightMargin=0.75*inch)
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name='TitleMain', parent=styles['Title'],
        fontSize=20, leading=26, spaceAfter=4, alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        name='InfoLine', parent=styles['Normal'],
        fontSize=11, leading=15, spaceAfter=2, alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        name='SecTitle', parent=styles['Heading1'],
        fontSize=13, leading=17, spaceBefore=10, spaceAfter=5
    ))
    styles.add(ParagraphStyle(
        name='SubTitle', parent=styles['Heading2'],
        fontSize=11, leading=14, spaceBefore=6, spaceAfter=3
    ))
    styles.add(ParagraphStyle(
        name='TextBody', parent=styles['Normal'],
        fontSize=10, leading=13, alignment=TA_JUSTIFY, spaceAfter=5
    ))
    styles.add(ParagraphStyle(
        name='CodeBlock', parent=styles['Code'],
        fontSize=7.5, leading=10, fontName='Courier',
        leftIndent=18, spaceAfter=5, spaceBefore=3
    ))

    story = []

    # CAPA
    story.append(Spacer(1, 1.8*inch))
    story.append(Paragraph('Detecção de Bad Smells', styles['TitleMain']))
    story.append(Paragraph('e Refatoração Segura', styles['TitleMain']))
    story.append(Spacer(1, 30))
    story.append(Paragraph('Disciplina: Teste de Software', styles['InfoLine']))
    story.append(Spacer(1, 40))
    story.append(Paragraph('Érica Alves Dos Santos', styles['InfoLine']))
    story.append(Paragraph('Matrícula: 799648', styles['InfoLine']))
    story.append(Spacer(1, 30))
    story.append(Paragraph(datetime.now().strftime('%B %Y'), styles['InfoLine']))
    story.append(PageBreak())

    # 1. INTRODUÇÃO
    story.append(Paragraph('1. Introdução', styles['SecTitle']))
    story.append(HRFlowable(width='100%', thickness=0.8, color=colors.HexColor('#444444'), spaceAfter=8))
    story.append(Paragraph(
        'Este trabalho apresenta a identificação e correção de bad smells em um '
        'projeto JavaScript que simula um serviço de geração de relatórios. O código '
        'original em <code>src/ReportGenerator.js</code> funciona, mas possui problemas '
        'de design que dificultam leitura, manutenção e testes.',
        styles['TextBody']
    ))
    story.append(Paragraph(
        'A abordagem utilizada foi: análise manual do código, configuração do ESLint '
        'com o plugin SonarJS para detecção automática, refatoração segura usando a '
        'suíte de testes existente como rede de segurança, e geração de um relatório '
        'documentando o processo.',
        styles['TextBody']
    ))

    # 2. SMELLS IDENTIFICADOS
    story.append(Paragraph('2. Smells Identificados', styles['SecTitle']))
    story.append(HRFlowable(width='100%', thickness=0.8, color=colors.HexColor('#444444'), spaceAfter=8))

    story.append(Paragraph('2.1 High Cognitive Complexity', styles['SubTitle']))
    story.append(Paragraph(
        'O método <code>generateReport</code> possui complexidade cognitiva de 27 '
        'conforme medido pelo SonarJS. O threshold configurado é 10. O aninhamento '
        'de estruturas de controle cria múltiplos caminhos de execução:',
        styles['TextBody']
    ))
    story.append(Paragraph(
        '  for (const item of items) {\n'
        '    if (user.role === \'ADMIN\') {\n'
        '      if (item.value > 1000) { ... }\n'
        '      if (reportType === \'CSV\') { ... }\n'
        '      else if (reportType === \'HTML\') { ... }\n'
        '    } else if (user.role === \'USER\') {\n'
        '      if (item.value <= 500) {\n'
        '        if (reportType === \'CSV\') { ... }\n'
        '        else if (reportType === \'HTML\') { ... }\n'
        '      }\n'
        '    }\n'
        '  }',
        styles['CodeBlock']
    ))
    story.append(Paragraph(
        'Com 27 pontos de complexidade, existem caminhos que podem não estar '
        'cobertos pelos testes, aumentando o risco de bugs em produção.',
        styles['TextBody']
    ))

    story.append(Paragraph('2.2 Duplicated Code', styles['SubTitle']))
    story.append(Paragraph(
        'A estrutura condicional que escolhe entre CSV e HTML se repete quatro '
        'vezes no mesmo método: cabeçalho, corpo para ADMIN, corpo para USER e '
        'rodapé. A formatação de cada linha CSV aparece duplicada nas linhas 36 '
        'e 47. Adicionar um novo formato exigiria alterar quatro locais diferentes.',
        styles['TextBody']
    ))

    story.append(Paragraph('2.3 Magic Numbers', styles['SubTitle']))
    story.append(Paragraph(
        'Os valores <code>1000</code> (linha 30) e <code>500</code> (linha 45) '
        'são usados sem nome descritivo. O primeiro define quando um item é '
        'prioritário para admins; o segundo, o limite de visibilidade para usuários '
        'comuns. Sem constantes nomeadas, a intenção do código fica obscura.',
        styles['TextBody']
    ))
    story.append(PageBreak())

    # 3. FERRAMENTA DE ANÁLISE
    story.append(Paragraph('3. Ferramenta de Análise', styles['SecTitle']))
    story.append(HRFlowable(width='100%', thickness=0.8, color=colors.HexColor('#444444'), spaceAfter=8))
    story.append(Paragraph(
        'O ESLint com plugin SonarJS foi configurado com as regras '
        '<code>sonarjs/cognitive-complexity</code> (threshold 10) e '
        '<code>sonarjs/no-collapsible-if</code>. O resultado no código original:',
        styles['TextBody']
    ))
    story.append(Paragraph(
        '  src/ReportGenerator.js\n'
        '    11:3   error  Cognitive Complexity from 27 to the 10 allowed\n'
        '    43:14  error  Merge this if statement with the nested one\n'
        '  2 problems (2 errors, 0 warnings)',
        styles['CodeBlock']
    ))
    story.append(Paragraph(
        'A ferramenta quantificou a complexidade com precisão (27), valor mais '
        'alto que a estimativa manual (~22). Também detectou o collapsible if, '
        'um problema que a análise manual poderia ter ignorado.',
        styles['TextBody']
    ))

    # 4. REFATORAÇÃO APLICADA
    story.append(Paragraph('4. Refatoração Aplicada', styles['SecTitle']))
    story.append(HRFlowable(width='100%', thickness=0.8, color=colors.HexColor('#444444'), spaceAfter=8))
    story.append(Paragraph(
        'O smell mais crítico — lógica duplicada combinada com método longo — foi '
        'tratado com Extract Method e Replace Conditional with Polymorphism. '
        'Foram criadas as classes <code>CSVReportFormatter</code> e '
        '<code>HTMLReportFormatter</code> com interface comum, e uma fábrica '
        '<code>createFormatter</code> que seleciona o formatador adequado.',
        styles['TextBody']
    ))
    story.append(Paragraph('Estrutura final do código refatorado:', styles['TextBody']))
    story.append(Paragraph(
        '  const ADMIN_PRIORITY_LIMIT = 1000;\n'
        '  const USER_VISIBLE_MAX = 500;\n'
        '\n'
        '  class CSVReportFormatter { header, formatItem, footer }\n'
        '  class HTMLReportFormatter { header, formatItem, footer }\n'
        '  function createFormatter(type) { ... }\n'
        '\n'
        '  function shouldShowItem(item, user) { ... }\n'
        '  function markPriority(item, user) { ... }\n'
        '\n'
        '  class ReportGenerator {\n'
        '    generateReport(type, user, items) {\n'
        '      // 12 linhas — limpo e legível\n'
        '    }\n'
        '  }',
        styles['CodeBlock']
    ))
    story.append(Paragraph(
        'O método original decidia formatação e negócio simultaneamente. Após a '
        'refatoração, <code>ReportGenerator</code> coordena o fluxo, os formatadores '
        'cuidam da apresentação, e as funções auxiliares encapsulam as regras de '
        'visibilidade e prioridade.',
        styles['TextBody']
    ))
    story.append(PageBreak())

    # 5. RESULTADOS E CONCLUSÃO
    story.append(Paragraph('5. Resultados e Conclusão', styles['SecTitle']))
    story.append(HRFlowable(width='100%', thickness=0.8, color=colors.HexColor('#444444'), spaceAfter=8))

    data = [
        ['Métrica', 'Antes', 'Depois'],
        ['Erros ESLint', '2', '0'],
        ['Complexidade cognitiva', '27', '< 10'],
        ['Números mágicos', '2', '0'],
        ['Testes passando', '4 de 5', '5 de 5'],
        ['Formatadores', 'Acoplados', 'Strategy Pattern'],
    ]
    t = Table(data, colWidths=[2*inch, 1.8*inch, 2.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#444444')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 7),
        ('TOPPADDING', (0, 0), (-1, 0), 7),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bbbbbb')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
    ]))
    story.append(t)
    story.append(Spacer(1, 14))

    story.append(Paragraph(
        'A suíte de testes existente funcionou como rede de segurança durante todo '
        'o processo. Cada refatoração foi validada imediatamente, garantindo que o '
        'comportamento externo foi preservado. Sem essa garantia, a confiança para '
        'reorganizar 60 linhas de lógica acoplada seria muito menor.',
        styles['TextBody']
    ))
    story.append(Paragraph(
        'A redução de bad smells resultou em código mais legível e com menor '
        'complexidade. Os formatadores agora podem ser testados isoladamente, e as '
        'regras de negócio estão em funções com responsabilidade única. O ciclo se '
        'auto-reforça: testes dão confiança para refatorar, e código limpo é mais '
        'fácil de testar.',
        styles['TextBody']
    ))

    doc.build(story)
    print(f'PDF gerado: {OUTPUT}')

if __name__ == '__main__':
    build()
