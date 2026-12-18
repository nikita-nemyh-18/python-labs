from pathlib import Path


def by_count(counts):
    return sorted(counts.items(), key=lambda pair: pair[1], reverse=True)


ips = {}
statuses = {}
paths = {}
total = 0
total_bytes = 0
skipped = 0

log_file = Path(__file__).with_name("logs.txt")
with log_file.open(encoding="utf-8-sig") as file:
    for line in file:
        if not line.strip():
            continue

        try:
            before, request, after = line.split('"', 2)
            ip = before.split()[0]
            method, path, protocol = request.split()
            status, size = after.split()[:2]
            size = int(size)
            if size < 0 or not status.isdigit() or len(status) != 3:
                raise ValueError
        except (ValueError, IndexError):
            skipped += 1
            continue

        ips[ip] = ips.get(ip, 0) + 1
        statuses[status] = statuses.get(status, 0) + 1
        paths[path] = paths.get(path, 0) + 1
        total += 1
        total_bytes += size

print("Обработано запросов:", total)
if skipped:
    print("Пропущено строк:", skipped)

print("\nТоп-5 IP-адресов")
for ip, count in by_count(ips)[:5]:
    print(f"{ip} — {count} ({count / total:.1%})")

print("\nСтатус-коды")
for status, count in by_count(statuses):
    print(f"{status} — {count} ({count / total:.1%})")

print("\nТоп-3 путей")
for path, count in by_count(paths)[:3]:
    print(f"{path} — {count}")

print("\nОбщий размер ответов:", total_bytes, "байт")
