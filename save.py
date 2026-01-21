import json
def get_save_file(method):
  try:
    save_file = open("eldoria_saves.json", method)
  except FileNotFoundError or FileExistsError:
    save_file = open("eldoria_saves.json", "w")
    save_file.write(json.dumps([], indent=2))
    save_file.close()
    save_file = open("eldoria_saves.json", method if method != "x" else "r")
  return save_file

def get_saves() -> list:
  save_file = get_save_file("r")
  content = save_file.read().strip()
  save_file.close()
  
  if not content:
    return []
  try: 
    return json.loads(content)
  except json.JSONDecodeError:
    return []

def save_game(player):
  saves = get_saves()
  for i in range(len(saves)):
    if saves[i]["save_name"] == player['save_name']:
      saves.pop(i)
      break
  save_file = get_save_file("w")
  saves.insert(0, player)
  save_file.seek(0)
  save_file.write(json.dumps(saves, indent=2))
  save_file.truncate()
  save_file.close()

def delete_save(save):
  saves = get_saves()
  for i in range(len(saves)):
    if saves[i]["save_name"] == save['save_name']:
      saves.pop(i)
      break
  save_file = get_save_file("w")
  save_file.write(json.dumps(saves, indent=2))
  save_file.close()
