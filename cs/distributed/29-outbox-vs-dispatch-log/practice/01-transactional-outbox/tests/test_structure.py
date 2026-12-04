"""구조 — 계층이 있는가 · 의존이 안쪽으로만 향하는가 · 조립 지점은 조립만 하는가.

제출 파일의 소스를 표준 라이브러리 ast 로 읽어 import 를 센다. 상대 import 는 절대 이름으로 풀고,
`from orders import infra` 는 `orders.infra` 로 센다. 실행해서 보는 것은 둘이다 — new_memory_store() 가 돌려준
저장소가 사는 계층, 새 프로세스에서 안쪽 계층만 import 했을 때 올라오는 계층.

제출물의 자리: 러너는 테스트 파일을 제출물과 같은 폴더(실행 폴더의 루트)에 놓는다 —
이 파일의 폴더가 곧 제출물의 루트다. 현재 폴더 · sys.path 에 기대지 않는다.
"""

import ast
import subprocess
import sys
from pathlib import Path

import pytest

SUBMISSION_ROOT = Path(__file__).resolve().parent
PACKAGE = "orders"
LAYERS = ("domain", "application", "infra")
BOOTSTRAP = SUBMISSION_ROOT / PACKAGE / "bootstrap.py"
# 조립 지점에 둘 함수 — 앱을 조립하는 build 와 기본 저장소를 만드는 new_memory_store
BOOTSTRAP_FUNCTIONS = ("build", "new_memory_store")
# 제출물 루트에 함께 놓이는 테스트의 파일 — 러너가 테스트를 제출물과 같은 폴더에 놓는다
TEST_SUPPORT_FILES = {"conftest.py", "fake_ports.py"}
# 계층마다 import 해도 되는 orders 의 다른 계층 — 의존은 안쪽(domain)으로만 향한다
ALLOWED = {
    "domain": set(),
    "application": {"domain"},
    "infra": {"domain", "application"},
}
# 이름을 글자로 숨겨 import 하는 길 — 판정할 수 없으므로 막는다
DYNAMIC_IMPORT_MODULES = {"importlib", "builtins"}
DYNAMIC_IMPORT_NAMES = {"__import__", "import_module", "exec", "eval", "compile", "__builtins__"}
DYNAMIC_IMPORT_ATTRIBUTES = {"__import__", "import_module", "modules", "__builtins__"}


def relative(path):
    return str(path.relative_to(SUBMISSION_ROOT))


def layer_files(layer):
    folder = SUBMISSION_ROOT / PACKAGE / layer
    return sorted(folder.rglob("*.py")) if folder.is_dir() else []


def all_checked_files():
    files = [path for layer in LAYERS for path in layer_files(layer)]
    return files + ([BOOTSTRAP] if BOOTSTRAP.is_file() else [])


def module_name_of(path):
    parts = list(path.relative_to(SUBMISSION_ROOT).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def parse(path):
    try:
        return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as error:
        pytest.fail(f"{relative(path)}:{error.lineno} 을 읽을 수 없다(문법 오류): {error.msg}")


def imported_modules(path):
    """(줄, 모듈 이름) — 상대 import 는 절대 이름으로 · `from a import b` 는 a 와 a.b 둘 다."""
    module = module_name_of(path)
    package_parts = module.split(".") if path.name == "__init__.py" else module.split(".")[:-1]
    found = []
    for node in ast.walk(parse(path)):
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
    if len(parts) >= 2 and parts[0] == PACKAGE:
        return parts[1]
    return None


def is_other_submission_module(module):
    """제출물 루트의 다른 최상위 모듈(orders 밖의 파일 · 폴더 · 테스트 보조 모듈)인가 — 표준 라이브러리는 아니다."""
    top = module.split(".")[0]
    if not top or top == PACKAGE:
        return False
    return (SUBMISSION_ROOT / top).is_dir() or (SUBMISSION_ROOT / f"{top}.py").is_file()


def is_test_file(name):
    return name in TEST_SUPPORT_FILES or (name.startswith("test_") and name.endswith(".py"))


# --- 있어야 할 것 ------------------------------------------------------------------------------


@pytest.mark.parametrize("layer", LAYERS)
def test_layer_package_has_code(layer):
    code_files = [path for path in layer_files(layer) if path.name != "__init__.py"]
    assert code_files, f"{PACKAGE}/{layer}/ 에 코드 파일(.py — __init__.py 말고)이 없다"


def test_submission_holds_only_the_package():
    extra = sorted(
        entry.name
        for entry in SUBMISSION_ROOT.iterdir()
        if entry.name != PACKAGE and entry.name != "__pycache__" and not entry.name.startswith(".")
        and not (entry.is_file() and is_test_file(entry.name))
    )
    assert not extra, (
        f"제출물의 최상위에는 {PACKAGE}/ 하나만 둔다 — 더 있는 것: {extra}. "
        f"코드는 {PACKAGE}/ 의 계층 안으로 옮긴다"
    )


def test_package_holds_only_the_bootstrap_and_the_layers():
    folder = SUBMISSION_ROOT / PACKAGE
    assert folder.is_dir(), f"{PACKAGE}/ 패키지가 없다"
    allowed = {"__init__.py", "bootstrap.py", "__pycache__", *LAYERS}
    extra = sorted(path.name for path in folder.iterdir() if path.name not in allowed)
    assert not extra, (
        f"{PACKAGE}/ 바로 아래에는 bootstrap.py 와 계층 폴더({', '.join(LAYERS)})만 둔다 — "
        f"코드는 계층 안으로 옮긴다: {extra}"
    )


# --- 의존 방향 ---------------------------------------------------------------------------------


@pytest.mark.parametrize("layer", LAYERS)
def test_layer_dependency_direction(layer):
    violations = {}  # "파일:줄" → 그 줄이 import 한 바깥 모듈(`from a import b` 의 a · a.b 가운데 앞의 것 하나)
    outside = {}  # "파일:줄" → orders 밖의 제출 모듈을 import 한 줄
    for path in layer_files(layer):
        for line, module in imported_modules(path):
            target = layer_of(module)
            if (target in LAYERS and target != layer and target not in ALLOWED[layer]) or target == "bootstrap":
                violations.setdefault(f"{relative(path)}:{line}", f"{relative(path)}:{line} → {module}")
            elif is_other_submission_module(module):
                outside.setdefault(f"{relative(path)}:{line}", f"{relative(path)}:{line} → {module}")
    allowed = ", ".join(sorted(ALLOWED[layer])) or "없음"
    assert not violations, (
        f"{layer} 계층은 다른 계층 가운데 [{allowed}] 만 import 할 수 있다(의존은 안쪽으로만 · 조립 지점은 누구도 import 하지 않는다): "
        + "; ".join(violations.values())
    )
    assert not outside, (
        f"{layer} 계층이 {PACKAGE} 밖의 제출 모듈을 import 한다 — 코드는 {PACKAGE}/ 의 계층 안에 둔다(표준 라이브러리는 된다): "
        + "; ".join(outside.values())
    )


def test_bootstrap_does_not_import_other_submission_modules():
    assert BOOTSTRAP.is_file(), f"{PACKAGE}/bootstrap.py 가 없다"
    outside = [f"{relative(BOOTSTRAP)}:{line} → {module}" for line, module in imported_modules(BOOTSTRAP) if is_other_submission_module(module)]
    assert not outside, (
        f"bootstrap.py 가 {PACKAGE} 밖의 제출 모듈을 import 한다 — 조립 지점은 {PACKAGE} 의 계층만 잇는다: " + "; ".join(sorted(set(outside)))
    )


def test_application_uses_the_domain():
    used = [
        f"{relative(path)}:{line}"
        for path in layer_files("application")
        for line, module in imported_modules(path)
        if layer_of(module) == "domain"
    ]
    assert used, "application 이 domain 을 하나도 import 하지 않는다 — 주문의 규칙(전이)은 domain 에 두고 application 이 쓴다"


def test_no_dynamic_import():
    found = []
    for path in all_checked_files():
        for line, module in imported_modules(path):
            if module.split(".")[0] in DYNAMIC_IMPORT_MODULES:
                found.append(f"{relative(path)}:{line} import {module}")
        for node in ast.walk(parse(path)):
            # 이름(`__import__(…)` · `exec(…)`)과 속성(`x.import_module` · `sys.modules`) — `re.compile` 같은 속성은 보지 않는다
            if isinstance(node, ast.Name) and node.id in DYNAMIC_IMPORT_NAMES:
                found.append(f"{relative(path)}:{node.lineno} {node.id}")
            if isinstance(node, ast.Attribute) and node.attr in DYNAMIC_IMPORT_ATTRIBUTES:
                found.append(f"{relative(path)}:{node.lineno} .{node.attr}")
    assert not found, "계층 · 조립 지점에서 이름을 글자로 숨겨 import 하지 않는다(의존 방향을 판정할 수 없다): " + "; ".join(found)


# --- 조립 지점 ---------------------------------------------------------------------------------


def test_bootstrap_only_assembles():
    assert BOOTSTRAP.is_file(), f"{PACKAGE}/bootstrap.py 가 없다"
    tree = parse(BOOTSTRAP)
    problems = []
    functions = {name: [] for name in BOOTSTRAP_FUNCTIONS}
    for index, node in enumerate(tree.body):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        if index == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            continue  # 모듈 docstring
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            functions[node.name].append(node)
            continue
        if isinstance(node, ast.If) and any(isinstance(inner, (ast.Import, ast.ImportFrom)) for inner in ast.walk(node)):
            problems.append(
                f"bootstrap.py:{node.lineno} if 블록 안의 import — `if TYPE_CHECKING:` 블록도 둘 수 없다"
                "(bootstrap 에는 import 문과 build · new_memory_store 함수만 · 타입 힌트가 필요하면 계층 쪽에 둔다)"
            )
            continue
        problems.append(f"bootstrap.py:{node.lineno} {type(node).__name__}" + (f" {node.name}" if hasattr(node, "name") else ""))
    for name, found in functions.items():
        assert len(found) == 1, (
            f"bootstrap.py 에 {name} 함수가 하나 있어야 한다(지금 {len(found)}개) — "
            f"다른 계층에서 import 한 이름은 세지 않는다. bootstrap 안에 `def {name}(...)` 로 둔다"
        )
        for node in ast.walk(found[0]):
            if node is not found[0] and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                problems.append(f"bootstrap.py:{node.lineno} {name} 안의 {type(node).__name__}")
    assert not problems, (
        "bootstrap.py 에는 import 문과 build · new_memory_store 함수만 둔다"
        "(클래스 · 다른 함수 · 함수 안의 함수 · lambda 는 계층으로 옮긴다): " + "; ".join(problems)
    )


def test_bootstrap_wires_the_application_and_the_infra():
    assert BOOTSTRAP.is_file(), f"{PACKAGE}/bootstrap.py 가 없다"
    used = {layer_of(module) for _, module in imported_modules(BOOTSTRAP)}
    missing = [layer for layer in ("application", "infra") if layer not in used]
    assert not missing, f"bootstrap.py 가 {missing} 를 import 하지 않는다 — 조립 지점은 계층을 만들어 잇는 곳이다"


def test_the_memory_store_lives_in_infra():
    from orders.bootstrap import new_memory_store

    store = new_memory_store()
    # 계층 폴더의 __init__.py 에 둔 클래스도 그 계층의 것이다(모듈 이름이 orders.infra)
    assert layer_of(type(store).__module__) == "infra", (
        f"new_memory_store() 가 돌려준 저장소({type(store).__module__}.{type(store).__qualname__})는 {PACKAGE}/infra/ 에 둔다"
    )


# --- 실행해서도 본다 ---------------------------------------------------------------------------


def loaded_layers_after_importing(layer):
    """새 프로세스에서 그 계층의 모듈만 import 했을 때 올라온 orders 의 계층들(import 할 때 일어나는 것만 본다)."""
    modules = [module_name_of(path) for path in layer_files(layer)]
    assert modules, f"{layer} 계층에 .py 파일이 없다"
    script = (
        "import sys\n"
        f"sys.path.insert(0, {str(SUBMISSION_ROOT)!r})\n"
        f"for name in {modules!r}: __import__(name)\n"
        f"print(','.join(sorted(m for m in sys.modules if m.startswith({PACKAGE + '.'!r}))))\n"
    )
    completed = subprocess.run([sys.executable, "-P", "-c", script], capture_output=True, text=True, timeout=4)
    assert completed.returncode == 0, f"{layer} 의 모듈을 import 하다 실패했다:\n{completed.stderr[-2000:]}"
    return {layer_of(name) for name in completed.stdout.strip().split(",") if name} - {None}


@pytest.mark.parametrize("layer", ["domain", "application"])
def test_importing_an_inner_layer_does_not_load_outer_layers(layer):
    outer = sorted(loaded_layers_after_importing(layer) - {layer} - ALLOWED[layer])
    assert not outer, f"{layer} 계층만 import 했는데 바깥 계층 {outer} 이 따라 올라왔다(패키지의 __init__.py 를 거쳐 오는지도 본다)"
