import json
text = ("id,город\n1,Азов\n2,Шахты")
yaml = ["# отчёт", "title: Отчёт за март", "decimals: 1", "active: true",  "columns:", "  - город", "  - цена"]

def csv_to_records(text):
    data = []
    lines = text.splitlines()

    head = lines[0].split(',')
    head = [item.strip() for item in head]

    for line in lines[1:]:
        if line.strip() == "":
            continue

        line = line.split(',')
        record = {}

        for i in range(len(line)):
            record[head[i]] = line[i].strip()

        data.append(record)

    return data


def parse_settings(yaml):
    records = {}

    for line in yaml:
        line = line.strip()

        if line == "" or line[0] == '#':
            continue

        if line.startswith('- '):
            records["columns"].append(line[2:])
        else:
            key, value = line.split(':')
            key = key.strip()
            value = value.strip()

            if value == "":
                records[key] = []
            elif value == 'true' or value == 'yes':
                records[key] = True
            elif value == 'false' or value == 'no':
                records[key] = False
            elif value.isdigit():
                records[key] = int(value)
            else:
                records[key] = value

    return records

print(parse_settings(yaml))


def merge_by_key(rows, extra, key="id"):
    result = []

    for row in rows:
        merged = row.copy()

        for extra_row in extra:
            if key in row and key in extra_row and row[key] == extra_row[key]:
                merged = extra_row.copy()
                merged.update(row)
                break

        result.append(merged)

    return result

def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)

             