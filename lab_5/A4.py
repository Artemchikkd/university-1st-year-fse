AUTHOR_NAME = "Ivan Ivanov"  # Укажи своё имя для первой строки отчёта

def decode_rle(seq):
    """Декодирует строку из формата RLE (например, 8A -> AAAAAAAA)."""
    result = []
    i = 0
    while i < len(seq):
        if seq[i].isdigit():
            count = int(seq[i])
            result.append(seq[i + 1] * count)
            i += 2
        else:
            result.append(seq[i])
            i += 1
    return "".join(result)

def load_sequences(filename):
    """Загружает белки из sequences.txt (формат: protein \t organism \t sequence)."""
    proteins = {}       # protein_name -> (organism, decoded_seq)
    records_list = []   # сохраняем порядок для операции search
    
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) >= 3:
                protein, organism, raw_seq = parts[0], parts[1], parts[2]
                decoded_seq = decode_rle(raw_seq)
                proteins[protein] = (organism, decoded_seq)
                records_list.append((protein, organism, decoded_seq))
    return proteins, records_list

def op_search(query_raw, records_list):
    query = decode_rle(query_raw)
    matches = []
    for protein, organism, seq in records_list:
        if query in seq:
            matches.append((organism, protein))
            
    lines = ["organism\t\t\t\tprotein"]
    if not matches:
        lines.append("NOT FOUND")
    else:
        for organism, protein in matches:
            lines.append(f"{organism}\t\t{protein}")
    return query, "\n".join(lines)

def op_diff(p1, p2, proteins):
    missing = [p for p in (p1, p2) if p not in proteins]
    if missing:
        return f"amino-acids difference:\nMISSING: {', '.join(missing)}"
        
    seq1 = proteins[p1][1]
    seq2 = proteins[p2][1]
    min_len = min(len(seq1), len(seq2))
    
    # Считаем различающиеся позиции + разницу в длине цепочек
    diff_count = sum(1 for a, b in zip(seq1[:min_len], seq2[:min_len]) if a != b)
    diff_count += abs(len(seq1) - len(seq2))
    
    return f"amino-acids difference:\n{diff_count}"

def op_mode(p_name, proteins):
    if p_name not in proteins:
        return f"amino-acid occurs:\nMISSING: {p_name}"
        
    seq = proteins[p_name][1]
    counts = {}
    for char in seq:
        counts[char] = counts.get(char, 0) + 1
        
    # Сортируем: сначала по убыванию количества (-x[1]), затем по алфавиту (x[0])
    best_acid, max_count = sorted(counts.items(), key=lambda x: (-x[1], x[0]))[0]
    return f"amino-acid occurs:\n{best_acid}\t\t\t{max_count}"

def main():
    proteins, records_list = load_sequences("sequences.txt")
    sep = "-" * 74
    output_lines = [
        AUTHOR_NAME,
        "Genetic Searching",
        sep
    ]
    
    with open("commands.txt", "r", encoding="utf-8") as f:
        op_num = 0
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            op_num += 1
            parts = line.split("\t")
            cmd = parts[0]
            num_str = f"{op_num:03d}"
            
            if cmd == "search":
                decoded_query, res = op_search(parts[1], records_list)
                output_lines.append(f"{num_str}   search   {decoded_query}")
                output_lines.append(res)
            elif cmd == "diff":
                res = op_diff(parts[1], parts[2], proteins)
                output_lines.append(f"{num_str}   diff   {parts[1]}   {parts[2]}")
                output_lines.append(res)
            elif cmd == "mode":
                res = op_mode(parts[1], proteins)
                output_lines.append(f"{num_str}   mode   {parts[1]}")
                output_lines.append(res)
                
            output_lines.append(sep)
            
    with open("genedata.txt", "w", encoding="utf-8") as out:
        out.write("\n".join(output_lines) + "\n")
    print("Готово! Результат записан в genedata.txt")

if __name__ == "__main__":
    main()

