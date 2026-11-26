#!/usr/bin/env python3
"""
Narrative Filter Scanner (AFN Scanner)
Utilitário de linha de comando para higienização e varredura primária (L0/L1)
de documentos de publicações editoriais (Markdown ou TXT extraídos).
"""

import argparse
import os
import re
import sys

def clean_and_extract_text(input_path, output_clean_path=None):
    """L0: Higieniza o arquivo removendo strings base64 e lixo visual binário."""
    if not os.path.exists(input_path):
        print(f"[ERRO] Arquivo não encontrado: {input_path}")
        sys.exit(1)

    with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    clean_lines = []
    base64_pattern = re.compile(r'data:image|iVBORw0|!\[\]|!\[.*\]\(data:')

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if base64_pattern.search(line):
            continue
        # Descartar linhas com cadeias muito longas sem espaços típicas de base64
        if len(stripped) > 80 and ' ' not in stripped:
            continue
        clean_lines.append(stripped)

    print(f"[*] Linhas brutas: {len(lines)}")
    print(f"[*] Linhas úteis preservadas (L0): {len(clean_lines)}")

    if output_clean_path:
        with open(output_clean_path, 'w', encoding='utf-8') as out:
            for l in clean_lines:
                out.write(l + '\n')
        print(f"[*] Texto limpo salvo em: {output_clean_path}")

    return clean_lines

def search_keywords(lines, keywords):
    """L1: Executa busca de termos-chave e mapeia linhas e ocorrências."""
    results = {}
    for kw in keywords:
        pattern = re.compile(re.escape(kw), re.IGNORECASE)
        matches = []
        for idx, line in enumerate(lines, 1):
            if pattern.search(line):
                matches.append((idx, line))
        results[kw] = matches

    return results

def main():
    parser = argparse.ArgumentParser(description="AFN Text Scanner - Higienização e Varredura de Publicações")
    parser.add_argument("--file", "-f", required=True, help="Caminho do arquivo Markdown ou TXT")
    parser.add_argument("--clean-out", "-o", help="Caminho opcional para salvar o texto higienizado")
    parser.add_argument("--keywords", "-k", help="Lista de palavras-chave separadas por vírgula")

    args = parser.parse_args()

    clean_lines = clean_and_extract_text(args.file, args.clean_out)

    if args.keywords:
        kw_list = [k.strip() for k in args.keywords.split(',') if k.strip()]
        print(f"\n[*] Executando varredura L1 para {len(kw_list)} termos...")
        hits = search_keywords(clean_lines, kw_list)

        for kw, matches in hits.items():
            print(f"\n=== Termo: '{kw}' ({len(matches)} ocorrências) ===")
            for line_no, text in matches[:5]:
                snippet = text[:140] + ("..." if len(text) > 140 else "")
                print(f"  [L{line_no}] {snippet}")
            if len(matches) > 5:
                print(f"  ... e mais {len(matches) - 5} ocorrências.")

if __name__ == "__main__":
    main()
