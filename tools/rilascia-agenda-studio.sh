#!/usr/bin/env bash
# Rilascio offline di Agenda. --ripristina ripubblica il modulo precedente.
set -euo pipefail

fail() { printf '%s\n' "$*" >&2; exit 1; }
mode=${1:---verifica}
[[ $# -le 1 && ( "$mode" == --verifica || "$mode" == --applica || "$mode" == --ripristina ) ]] ||
  fail 'Usare --verifica, --applica oppure --ripristina.'

release=$(cd -- "$(dirname -- "$0")" && pwd -P)
repo="$HOME/diy-2way-monitors-home"
lib="$HOME/.local/lib/diy-studio-maintenance"
module=manutenzione_studio.py
bundle="$release/studio-agenda.bundle"
git_studio() { git -C "$repo" "$@"; }
clean_clone() {
  local status
  status=$(git --no-optional-locks -C "$repo" status --porcelain) || return
  [[ -z "$status" ]]
}
sha_file() { sha256sum -- "$1" | cut -d ' ' -f1; }

mapfile -t checks < "$release/SHA256SUMS"
assets=(rilascia-agenda-studio.sh rilascio.txt studio-agenda.bundle)
[[ ${#checks[@]} == ${#assets[@]} ]] || fail 'Manifesto del rilascio incompleto.'
for index in "${!assets[@]}"; do
  row=${checks[$index]}
  [[ ${row:0:64} =~ ^[0-9a-f]{64}$ && "${row:64}" == "  ${assets[$index]}" ]] ||
    fail 'Voci inattese nel manifesto del rilascio.'
done
(cd -- "$release" && sha256sum --strict --check SHA256SUMS)
mapfile -t meta < "$release/rilascio.txt"
[[ ${#meta[@]} == 5 ]] || fail 'Metadati del rilascio incompleti.'
base=${meta[0]} target=${meta[1]} installed_previous=${meta[2]} target_sha=${meta[3]} prior_origin=${meta[4]}
[[ "$base" =~ ^[0-9a-f]{40}$ && "$target" =~ ^[0-9a-f]{40}$ && "$installed_previous" =~ ^[0-9a-f]{40}$ &&
   "$target_sha" =~ ^[0-9a-f]{64}$ && "$prior_origin" =~ ^rilascio-studio-ms[0-9]+/studio-ms[0-9]+\.bundle$ ]] ||
  fail 'Metadati del rilascio non validi.'

[[ -d "$repo/.git" && -d "$lib" && -f "$lib/$module" && ! -L "$lib/$module" ]] ||
  fail 'Clone o modulo installato di Agenda assente.'
[[ $(git bundle list-heads "$bundle" refs/heads/main) == "$target refs/heads/main" ]] ||
  fail 'Commit nel bundle inatteso.'
git_studio bundle verify "$bundle"
if [[ "$mode" != --verifica ]]; then
  exec 8<"$lib"
  flock -n 8 || fail 'Un altro aggiornamento di Agenda è in corso.'
fi

[[ $(git_studio symbolic-ref --quiet --short HEAD) == main ]] || fail 'Il clone deve essere sul ramo main.'
[[ $(git_studio rev-parse --symbolic-full-name '@{upstream}') == refs/remotes/origin/main ]] ||
  fail 'Il ramo main deve seguire origin/main.'
clean_clone || fail 'Il clone contiene lavoro locale.'
head=$(git_studio rev-parse HEAD)
upstream=$(git_studio rev-parse '@{upstream}')
origin=$(git_studio remote get-url origin)
[[ ( "$head" == "$base" || "$head" == "$target" ) && ( "$upstream" == "$base" || "$upstream" == "$target" ) ]] ||
  fail 'Commit iniziale o riferimento remoto inatteso.'
[[ "$origin" == "$HOME/$prior_origin" || "$origin" == "$bundle" ]] || fail 'Origine offline inattesa.'

previous_sha=$(git_studio show "$installed_previous:tools/$module" | sha_file -)
installed_sha=$(sha_file "$lib/$module")
[[ "$installed_sha" == "$previous_sha" || "$installed_sha" == "$target_sha" ]] ||
  fail 'Il modulo installato di Agenda contiene modifiche locali.'
systemctl --user is-active diy-studio-maintenance.timer

if [[ "$mode" == --verifica ]]; then
  printf 'Verificato Agenda Studio da %s a %s.\n' "$head" "$target"
  exit 0
fi

publish_module() {
  local commit=$1 expected=$2 temporary
  [[ $(sha_file "$lib/$module") != "$expected" ]] || return 0
  temporary=$(mktemp "$lib/.manutenzione-agenda.XXXXXXXX")
  if git_studio show "$commit:tools/$module" > "$temporary" &&
      [[ $(sha_file "$temporary") == "$expected" ]] && chmod 0644 "$temporary" &&
      mv -f -- "$temporary" "$lib/$module"; then
    return 0
  fi
  rm -f -- "$temporary"
  fail 'Pubblicazione del modulo Agenda fallita.'
}

if [[ "$mode" == --ripristina ]]; then
  publish_module "$installed_previous" "$previous_sha"
  printf 'Modulo Agenda ripristinato da %s. Clone a %s.\n' "$installed_previous" "$head"
else
  if [[ "$head" != "$target" ]]; then
    git_studio fetch --no-tags "$bundle" refs/heads/main
    [[ $(git_studio rev-parse FETCH_HEAD) == "$target" && $(git_studio rev-parse HEAD) == "$head" ]] &&
      clean_clone || fail 'Il clone è cambiato durante il trasferimento.'
  fi
  [[ $(git_studio show "$target:tools/$module" | sha_file -) == "$target_sha" ]] ||
    fail 'Il modulo nel commit non coincide con i metadati.'
  if [[ "$head" != "$target" ]]; then
    git_studio merge --ff-only --no-overwrite-ignore "$target"
  fi
  if [[ "$upstream" != "$target" ]]; then
    git_studio update-ref refs/remotes/origin/main "$target" "$upstream"
  fi
  if [[ "$origin" != "$bundle" ]]; then
    git_studio remote set-url origin "$bundle"
  fi
  publish_module "$target" "$target_sha"
  [[ $(git_studio rev-parse HEAD) == "$target" && $(git_studio rev-parse '@{upstream}') == "$target" ]] ||
    fail 'Il clone e il suo riferimento remoto non coincidono con il rilascio.'
  printf 'Agenda Studio aggiornata a %s.\n' "$target"
fi

printf 'SHA-256 modulo Agenda: %s\n' "$(sha_file "$lib/$module")"
python3 -B "$repo/tools/interventi_studio.py" stato
agenda_status=0
python3 -B "$lib/$module" --agenda || agenda_status=$?
[[ "$agenda_status" -le 1 ]] || fail 'Il modulo Agenda non ha letto correttamente il calendario.'
