"""구조 테스트 — 계층이 있는가 · 계층 사이의 의존 방향 · 요청이 계층을 차례로 지나는가.

import 는 제출 파일의 소스를 ast 로 읽어 본다(실행하지 않고). 실행해서 보는 것은 셋이다:
안쪽 계층만 import 한 새 프로세스 · 조립한 객체가 사는 계층 · 요청 하나가 실제로 지나는 계층.

제출물의 자리: 러너는 테스트 파일을 제출물과 같은 폴더(실행 폴더의 루트)에 놓는다 —
이 파일의 폴더가 곧 제출물의 루트다(`Path(__file__).resolve().parent`). cwd · sys.path 에 기대지 않는다.
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

from recording_store import RecordingStore

SUBMISSION_ROOT = Path(__file__).resolve().parent
PACKAGE = "orderpoint"
ASSEMBLY = "orderpoint.bootstrap"
LAYERS = ("domain", "application", "infra", "api")
# 계층마다 import 해도 되는 orderpoint 의 계층(자기 자신은 늘 된다)
ALLOWED = {
    "domain": set(),
    "application": {"domain"},
    "infra": {"domain", "application"},
    "api": {"domain", "application"},
}
# 패키지 바로 아래에 둘 수 있는 것 — 네 계층 폴더와 이 둘
TOP_FILES = {"__init__.py", "bootstrap.py"}
# 이름을 글자로 숨겨 import 하는 길 — 계층 파일에서 쓰지 않는다(판정할 수 없으므로 막는다)
DYNAMIC_IMPORT_MODULES = {"importlib", "builtins"}
DYNAMIC_IMPORT_NAMES = {"__import__", "import_module", "exec", "eval", "compile", "__builtins__"}
DYNAMIC_IMPORT_ATTRIBUTES = {"__import__", "import_module", "modules", "__builtins__"}


# --- 소스 읽기 ------------------------------------------------------------------------------


def layer_files(layer):
    folder = SUBMISSION_ROOT / PACKAGE / layer
    return sorted(folder.rglob("*.py")) if folder.is_dir() else []


def all_layer_files():
    return [(layer, path) for layer in LAYERS for path in layer_files(layer)]


def shown(path):
    return str(path.relative_to(SUBMISSION_ROOT))


def module_name_of(path):
    parts = list(path.relative_to(SUBMISSION_ROOT).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def parsed(path):
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def imported_modules(path):
    """(줄, 모듈 이름) — 상대 import 는 절대 이름으로 푼다 · `from a import b` 는 a 와 a.b 둘 다 센다."""
    module = module_name_of(path)
    package_parts = module.split(".") if path.name == "__init__.py" else module.split(".")[:-1]
    found = []
    for node in ast.walk(parsed(path)):
        if isinstance(node, ast.Import):
            found += [(node.lineno, alias.name) for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = package_parts[: len(package_parts) - (node.level - 1)]
                target = ".".join(base + ([node.module] if node.module else []))
            else:
                target = node.module or ""
            found.append((node.lineno, target))
            found += [(node.lineno, f"{target}.{alias.name}") for alias in node.names if alias.name != "*"]
    return found


def layer_of(module):
    parts = module.split(".")
    return parts[1] if len(parts) >= 2 and parts[0] == PACKAGE else None


def is_other_submission_module(module):
    """제출물 루트의 다른 최상위 모듈(패키지 밖의 파일 · 테스트 보조 모듈)인가."""
    top = module.split(".")[0]
    if not top or top == PACKAGE:
        return False
    return (SUBMISSION_ROOT / top).is_dir() or (SUBMISSION_ROOT / f"{top}.py").is_file()


# --- 자리 ---------------------------------------------------------------------------------


def test_assembly_point_exists():
    assert (SUBMISSION_ROOT / PACKAGE / "bootstrap.py").is_file(), f"{PACKAGE}/bootstrap.py(조립 지점)가 없다"


@pytest.mark.parametrize("layer", LAYERS)
def test_layer_package_has_code(layer):
    code_files = [path for path in layer_files(layer) if path.name != "__init__.py"]
    assert code_files, f"{PACKAGE}/{layer}/ 에 코드 파일(.py — __init__.py 말고)이 없다"


def test_package_holds_only_layers_and_assembly():
    package = SUBMISSION_ROOT / PACKAGE
    extra = sorted(
        entry.name
        for entry in package.iterdir()
        if entry.name != "__pycache__"
        and not (entry.is_dir() and entry.name in LAYERS)
        and not (entry.is_file() and entry.name in TOP_FILES)
    )
    assert not extra, (
        f"{PACKAGE}/ 바로 아래에는 네 계층 폴더({' · '.join(LAYERS)})와 {' · '.join(sorted(TOP_FILES))} 만 둔다 — "
        f"더 있는 것: {extra}. 코드는 어느 계층의 것인지 정해 그 폴더로 옮긴다"
    )


# --- 의존 방향(소스) ----------------------------------------------------------------------


@pytest.mark.parametrize("layer", LAYERS)
def test_layer_dependency_direction(layer):
    allowed = ALLOWED[layer] | {layer}
    violations = []
    for path in layer_files(layer):
        for line, module in imported_modules(path):
            target = layer_of(module)
            if target in LAYERS and target not in allowed:
                violations.append(f"{shown(path)}:{line} 의 import {module} — {layer} 계층은 {target} 계층을 import 하지 않는다")
            elif module == ASSEMBLY or module.startswith(ASSEMBLY + "."):
                violations.append(f"{shown(path)}:{line} 의 import {module} — 계층은 조립 지점(bootstrap)을 import 하지 않는다")
            elif is_other_submission_module(module):
                violations.append(f"{shown(path)}:{line} 의 import {module} — {PACKAGE} 밖의 제출 파일을 import 하지 않는다")
    allowed_text = " · ".join(sorted(ALLOWED[layer])) or "없음(표준 라이브러리만)"
    assert not violations, f"{layer} 계층이 import 해도 되는 계층: {allowed_text}\n" + "\n".join(violations)


@pytest.mark.parametrize("layer", LAYERS)
def test_layer_has_no_dynamic_import(layer):
    found = []
    for path in layer_files(layer):
        for line, module in imported_modules(path):
            if module.split(".")[0] in DYNAMIC_IMPORT_MODULES:
                found.append(f"{shown(path)}:{line} 의 import {module}")
        for node in ast.walk(parsed(path)):
            # 이름(`__import__(…)` · `exec(…)`)과 속성(`x.import_module` · `sys.modules`) — `re.compile` 같은 속성은 보지 않는다
            if isinstance(node, ast.Name) and node.id in DYNAMIC_IMPORT_NAMES:
                found.append(f"{shown(path)}:{node.lineno} 의 {node.id}")
            if isinstance(node, ast.Attribute) and node.attr in DYNAMIC_IMPORT_ATTRIBUTES:
                found.append(f"{shown(path)}:{node.lineno} 의 .{node.attr}")
    assert not found, (
        "계층 파일에서 import 를 글자로 숨기지 않는다(importlib · builtins · __builtins__ · __import__ · exec · eval · compile · sys.modules) — "
        "의존 방향을 읽을 수 없다:\n" + "\n".join(found)
    )


# --- 의존 방향(실행) ----------------------------------------------------------------------


@pytest.mark.parametrize("layer, outer", [("domain", {"application", "infra", "api"}), ("application", {"infra", "api"})])
def test_importing_inner_layer_does_not_load_outer_layers(layer, outer):
    """안쪽 계층의 모듈만 import 한 새 프로세스에 바깥 계층이 올라오지 않는다(import 할 때 일어나는 것만 본다)."""
    modules = [module_name_of(path) for path in layer_files(layer)]
    assert modules, f"{PACKAGE}/{layer}/ 폴더에 .py 가 없다"
    script = (
        "import sys\n"
        f"sys.path.insert(0, {str(SUBMISSION_ROOT)!r})\n"
        f"for name in {modules!r}: __import__(name)\n"
        f"print(','.join(sorted(m for m in sys.modules if m.startswith({PACKAGE + '.'!r}))))\n"
    )
    completed = subprocess.run([sys.executable, "-P", "-c", script], capture_output=True, text=True, timeout=20)
    assert completed.returncode == 0, f"{layer} 계층의 모듈을 import 하다 실패했다:\n{completed.stderr[-2000:]}"
    loaded = [name for name in completed.stdout.strip().split(",") if name]
    came_up = [name for name in loaded if layer_of(name) in outer or name == ASSEMBLY]
    assert not came_up, (
        f"{layer} 계층만 import 했는데 바깥이 따라 올라왔다: {came_up} — "
        f"{layer} 계층의 파일이나 {PACKAGE}/__init__.py 가 바깥을 import 하는지(글자로 숨긴 import 포함) 본다"
    )


def test_assembled_objects_live_in_their_layers():
    from orderpoint.bootstrap import build, new_memory_store

    store = new_memory_store({"user-1": 5000}, [{"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000}])
    app = build(store)
    # 계층 폴더의 __init__.py 에 둔 클래스도 그 계층의 것이다(모듈 이름이 orderpoint.infra · orderpoint.api)
    assert layer_of(type(store).__module__) == "infra", (
        f"new_memory_store 가 돌려준 저장소({type(store).__module__}.{type(store).__qualname__})는 {PACKAGE}/infra/ 에 둔다"
    )
    assert layer_of(type(app).__module__) == "api", (
        f"build 가 돌려준 객체({type(app).__module__}.{type(app).__qualname__})는 {PACKAGE}/api/ 에 둔다"
    )


def layers_run_during(call):
    """call() 동안 실행된 orderpoint 의 함수가 사는 계층들."""
    seen = set()

    def profile(frame, event, argument):
        if event == "call":
            name = frame.f_globals.get("__name__", "")
            if isinstance(name, str) and name.startswith(PACKAGE + "."):
                seen.add(layer_of(name) or name)

    previous = sys.getprofile()
    sys.setprofile(profile)
    try:
        result = call()
    finally:
        sys.setprofile(previous)
    return seen, result


def test_request_passes_through_api_application_domain():
    """요청 하나가 api → application → domain 을 실제로 지난다 — 한 계층에 다 몰아 두지 않는다.
    저장소는 테스트의 가짜를 끼운다: 그때 infra 의 코드는 한 줄도 돌지 않아야 한다(application 은 포트만 안다)."""
    from orderpoint.bootstrap import build

    store = RecordingStore({"user-1": 5000}, [{"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000}])
    app = build(store)
    request = {"method": "POST", "path": "/orders/order-1/point", "requester_id": "user-1", "body": {"use_point_amount": 3000}}
    seen, response = layers_run_during(lambda: app.handle(request))
    assert response.get("status") == 200, f"정상 요청이 200 이 아니다: {response}"
    missing = {"api", "application", "domain"} - seen
    assert not missing, (
        f"요청을 처리하는 동안 돌지 않은 계층: {sorted(missing)} — 요청의 꼴은 api, 유스케이스는 application, "
        "규칙은 domain 에서 돈다"
    )
    assert "infra" not in seen, (
        "가짜 저장소를 끼웠는데 infra 의 코드가 돌았다 — application · api 가 포트 대신 infra 를 직접 부르는지 본다"
    )
