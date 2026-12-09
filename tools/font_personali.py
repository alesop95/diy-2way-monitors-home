"""Trova i font di account senza dipendere dagli artefatti di un vecchio build."""
import hashlib
import os
from pathlib import Path

FONT_FILES=('Lato-Regular.ttf','RobotoSlab-Regular.otf')
SKILL_FONTS = Path("skills/privato-tecnico-sobrio/assets/fonts")


def resolve_fonts(directory=None,required=FONT_FILES,*,environment=None,home=None):
    environment=os.environ if environment is None else environment
    home=Path.home() if home is None else Path(home)
    configured=directory if directory is not None else environment.get('DIY_STUDIO_FONT_DIR')
    if configured is not None:
        folder=Path(configured).expanduser().resolve()
        missing=[name for name in required if not (folder/name).is_file()]
        if missing:
            raise FileNotFoundError('Font personali mancanti: '+', '.join(missing)+
                                    '. Correggere --font-dir o DIY_STUDIO_FONT_DIR.')
        return folder
    candidates=[]
    for variable in ('CODEX_HOME','CLAUDE_CONFIG_DIR'):
        if environment.get(variable):
            candidates.append(Path(environment[variable]) / SKILL_FONTS)
    candidates.extend(home / name / SKILL_FONTS for name in ('.codex','.claude'))
    if environment.get('LOCALAPPDATA'):
        candidates.append(Path(environment['LOCALAPPDATA'])/'Microsoft/Windows/Fonts')
    if environment.get('WINDIR'):
        candidates.append(Path(environment['WINDIR'])/'Fonts')
    candidates.append(home/'.local/share/fonts')
    for folder in candidates:
        if all((folder/name).is_file() for name in required):return folder.resolve()
    raise FileNotFoundError('Font personali non trovati. Indicare --font-dir o DIY_STUDIO_FONT_DIR; '
                            'nessuna installazione automatica.')


def font_hashes(directory,required=FONT_FILES):
    return {name:hashlib.sha256((directory/name).read_bytes()).hexdigest() for name in required}
