"""Execute documented installation commands with recording stubs, never real hosts."""
import json
import os
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import struct
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL_PAGES = [
    "install.md",
    "zh-cn-install.md",
    "ja-install.md",
    "ko-install.md",
    "tr-install.md",
]
EXPECTED_COMMANDS = [
    ("npx", ["@omagents/omagents"]),
    ("npx", ["@omagents/omagents-codex"]),
    ("dsh", ["plugin", "--profile", "web", "add", "@omagents/omagents-dsh"]),
    ("npx", ["@omagents/omagents-pi"]),
]
HOME_PAGES = {
    "en": "_index.md",
    "zh": "zh-cn/_index.md",
    "ja": "ja/_index.md",
    "ko": "ko/_index.md",
    "tr": "tr/_index.md",
}
HOME_ROUTES = {
    "en": "index.html",
    "zh": "zh-cn/index.html",
    "ja": "ja/index.html",
    "ko": "ko/index.html",
    "tr": "tr/index.html",
}
DOCS_URLS = {"en": "/topics/", "zh": "/topics/zh-cn/", "ja": "/topics/ja/", "ko": "/topics/ko/", "tr": "/topics/tr/"}
HOME_LOCALES = {
    "en": {"prefix": "", "available": "Available", "design": "Design phase", "runtime": "Runtime not implemented. The approved design, implementation plan, and runbooks are available now.", "authorize": "Authorize", "workflow": "Designed workflow", "human": "Human review and merge", "job_board": "Job Board state and recovery remain host-specific", "overbroad_job_board": "durable Job Board state", "jobs_badge": "Host-native jobs", "release": "0.31.0 RC adds Deep Research plan briefs with one-step evidence completion and Pi's live tool strip, alongside 31 skills, MCP, host-native jobs, and shared LSP."},
    "zh": {"prefix": "zh-cn-", "available": "已发布", "design": "设计阶段", "runtime": "运行时尚未实现。已批准的设计规格、实施计划与 runbooks 现已发布。", "authorize": "授权", "workflow": "设计工作流", "human": "人工评审与合并", "job_board": "Job Board 状态与恢复语义按宿主区分", "overbroad_job_board": "持久 Job Board 状态", "jobs_badge": "宿主原生任务", "release": "0.31.0 RC 新增 Deep Research 计划简报、一步完成证据写入的 helper 与 Pi 实时工具条，并保留 31 个 skills、MCP、宿主原生任务和共享 LSP。"},
    "ja": {"prefix": "ja-", "available": "利用可能", "design": "設計段階", "runtime": "ランタイムは未実装です。承認済みの設計仕様、実装計画、runbooks を公開しています。", "authorize": "認可", "workflow": "設計されたワークフロー", "human": "人間によるレビューとマージ", "job_board": "Job Board の状態と復旧の意味はホストごとに異なります", "overbroad_job_board": "永続 Job Board 状態", "jobs_badge": "ホストネイティブ jobs", "release": "0.31.0 RC は Deep Research の plan brief、1ステップの evidence 完了 helper、Pi のライブツールストリップを追加し、31 skills、MCP、ホストネイティブ jobs、共有 LSP を提供します。"},
    "ko": {"prefix": "ko-", "available": "사용 가능", "design": "설계 단계", "runtime": "런타임은 아직 구현되지 않았습니다. 승인된 설계 사양, 구현 계획, runbooks를 지금 확인할 수 있습니다.", "authorize": "권한 부여", "workflow": "설계된 워크플로", "human": "사람의 검토 및 병합", "job_board": "Job Board 상태와 복구 의미는 호스트에 따라 다릅니다", "overbroad_job_board": "영구 Job Board 상태", "jobs_badge": "호스트 네이티브 작업", "release": "0.31.0 RC는 Deep Research plan brief, 한 단계 evidence 완료 helper, Pi 라이브 도구 스트립을 추가하며 31개 skills, MCP, 호스트 네이티브 작업, 공유 LSP를 제공합니다."},
    "tr": {"prefix": "tr-", "available": "Kullanılabilir", "design": "Tasarım aşaması", "runtime": "Çalışma zamanı henüz uygulanmadı. Onaylanmış tasarım belirtimi, uygulama planı ve runbook'lar şimdi kullanılabilir.", "authorize": "Yetkilendir", "workflow": "Tasarlanmış iş akışı", "human": "İnsan incelemesi ve birleştirme", "job_board": "Job Board durumu ve kurtarma anlamı host'a göre değişir", "overbroad_job_board": "kalıcı Job Board durumu", "jobs_badge": "Host'a özgü işler", "release": "0.31.0 RC; Deep Research plan brief'leri, tek adımlı evidence tamamlama yardımcısı ve Pi canlı araç şeridi ekler; 31 beceri, MCP, host'a özgü işler ve paylaşılan LSP sunar."},
}
STEWARD_STATUS = {
    "en": {"status": "Implemented MVP · released", "status_note": "Implemented MVP runtime, CLI, and offline tests; released (v0.2.0) and pre-pilot. Production draft-pr writes still require real-Podman, adversarial acceptance, and the openstor go/no-go checklist.", "quickstart_status": "Pre-pilot", "workflow": "Implemented workflow", "legacy_design": "Design phase", "legacy_runtime": "runtime not implemented"},
    "zh": {"status": "已实现 MVP · 已发布", "status_note": "MVP 运行时、CLI 与离线测试已实现；已发布（v0.2.0），尚未通过 pilot。生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单。", "quickstart_status": "尚未通过 pilot", "workflow": "已实现工作流", "legacy_design": "设计阶段", "legacy_runtime": "运行时尚未实现"},
    "ja": {"status": "実装済み MVP · 公開済み", "status_note": "MVP ランタイム、CLI、オフライン tests は実装済みで、公開済み（v0.2.0）かつ pilot 未完了です。本番 draft-pr 書き込みには real-Podman、敵対的受入れ検査、openstor go/no-go チェックリストが必要です。", "quickstart_status": "pilot 未完了", "workflow": "実装済みワークフロー", "legacy_design": "設計段階", "legacy_runtime": "ランタイムは未実装"},
    "ko": {"status": "구현된 MVP · 공개됨", "status_note": "MVP 런타임, CLI, 오프라인 테스트가 구현되었고 공개되었습니다(v0.2.0). pilot은 완료되지 않았습니다. 프로덕션 draft-pr 쓰기에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요합니다.", "quickstart_status": "pilot 미완료", "workflow": "구현된 워크플로", "legacy_design": "설계 단계", "legacy_runtime": "런타임은 아직 구현되지 않았습니다"},
    "tr": {"status": "Uygulanmış MVP · Yayımlandı", "status_note": "MVP çalışma zamanı, CLI ve çevrimdışı testler uygulandı; yayımlandı (v0.2.0) ve pilot tamamlanmadı. Üretim draft-pr yazmaları için real-Podman, adversarial kabul ve openstor go/no-go listesi gerekir.", "quickstart_status": "Pilot tamamlanmadı", "workflow": "Uygulanmış iş akışı", "legacy_design": "Tasarım aşaması", "legacy_runtime": "çalışma zamanı henüz uygulanmadı"},
}
GITEA_LIMITS = {
    "en": ("available failure logs", "Gitea does not provide failure logs in the MVP"),
    "zh": ("可用的失败日志", "Gitea 在 MVP 中不提供失败日志"),
    "ja": ("利用可能な失敗ログ", "MVP では Gitea の失敗ログを取得できない"),
    "ko": ("사용 가능한 실패 로그", "MVP에서는 Gitea 실패 로그를 사용할 수 없"),
    "tr": ("mevcut hata log'ları", "MVP'de Gitea hata log'ları alınamaz"),
}
PRODUCTION_GATES = {
    "en": ("real-Podman", "adversarial acceptance", "openstor pilot"),
    "zh": ("real-Podman", "对抗性验收", "openstor pilot"),
    "ja": ("real-Podman", "敵対的受入れ検査", "openstor pilot"),
    "ko": ("real-Podman", "적대적 수용 검사", "openstor pilot"),
    "tr": ("real-Podman", "adversarial kabul", "openstor pilot"),
}
INSTALLER_SAFETY = {
    "en": ("no secret output", "never writes to a repository"),
    "zh": ("不打印密钥", "不向任何仓库写入"),
    "ja": ("シークレットは表示しません", "リポジトリに書き込みません"),
    "ko": ("시크릿은 출력하지 않음", "저장소에 쓰지 않"),
    "tr": ("gizli değerler yazdırılmaz", "depoya yazmaz"),
}
PREFLIGHT_REVIEW = {
    "en": "Review the generated configuration",
    "zh": "检查生成的配置",
    "ja": "生成された設定を確認",
    "ko": "생성된 구성을 확인",
    "tr": "Oluşturulan yapılandırmayı incele",
}
EXPECTED_QUICKSTART = """# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi"""
EXPECTED_STEWARD_QUICKSTART = r"""# Required: STEWARD_REPO_URL, STEWARD_REPO_TOKEN, STEWARD_MODEL_API_KEY
curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... bash
# then: run steward doctor and inspect the deployment
docker compose -f ./steward/docker-compose.yaml exec steward steward validate-config --config /etc/steward/steward.yaml
docker compose -f ./steward/docker-compose.yaml exec steward steward doctor --config /etc/steward/steward.yaml
docker compose -f ./steward/docker-compose.yaml exec steward steward scan --once --kind issue --config /etc/steward/steward.yaml
docker compose -f ./steward/docker-compose.yaml ps
docker compose -f ./steward/docker-compose.yaml logs --tail 50 steward"""
EXPECTED_STEWARD_BADGES = {
    "en": ["Implemented MVP · released", "Podman sandbox", "Human review"],
    "zh": ["已实现 MVP · 已发布", "Podman 沙箱", "人工评审"],
    "ja": ["実装済み MVP · 公開済み", "Podman サンドボックス", "人間によるレビュー"],
    "ko": ["구현된 MVP · 공개됨", "Podman 샌드박스", "사람 검토"],
    "tr": ["Uygulanmış MVP · Yayımlandı", "Podman sandbox", "İnsan incelemesi"],
}


def load_home_data(relative_path):
    text = (ROOT / "content" / relative_path).read_text(encoding="utf-8")
    return tomllib.loads(text.split("+++", 2)[1])


def load_home_frontmatter(relative_path):
    return load_home_data(relative_path)["extra"]


def data_shape(value):
    if isinstance(value, dict):
        return {key: data_shape(item) for key, item in value.items()}
    if isinstance(value, list):
        return [data_shape(item) for item in value]
    return type(value).__name__


def assert_nonempty_data(testcase, value, path="extra"):
    if isinstance(value, dict):
        for key, item in value.items():
            assert_nonempty_data(testcase, item, f"{path}.{key}")
    elif isinstance(value, list):
        testcase.assertTrue(value, f"{path} must not be empty")
        for index, item in enumerate(value):
            assert_nonempty_data(testcase, item, f"{path}[{index}]")
    elif isinstance(value, str):
        testcase.assertTrue(value.strip(), f"{path} must not be empty")


TOPIC_PAIRS = {
    "install": ["install", "zh-cn-install", "ja-install", "ko-install", "tr-install"],
    "hosts": ["hosts", "zh-cn-hosts", "ja-hosts", "ko-hosts", "tr-hosts"],
    "updating": ["updating", "zh-cn-updating", "ja-updating", "ko-updating", "tr-updating"],
    "skills": ["skills", "zh-cn-skills", "ja-skills", "ko-skills", "tr-skills"],
    "mcp": ["mcp", "zh-cn-mcp", "ja-mcp", "ko-mcp", "tr-mcp"],
    "parallel-jobs": [
        "parallel-jobs",
        "zh-cn-parallel-jobs",
        "ja-parallel-jobs",
        "ko-parallel-jobs",
        "tr-parallel-jobs",
    ],
    "loop-engineering": [
        "loop-engineering",
        "zh-cn-loop-engineering",
        "ja-loop-engineering",
        "ko-loop-engineering",
        "tr-loop-engineering",
    ],
    "deep-research": [
        "deep-research",
        "zh-cn-deep-research",
        "ja-deep-research",
        "ko-deep-research",
        "tr-deep-research",
    ],
    "lsp": ["lsp", "zh-cn-lsp", "ja-lsp", "ko-lsp", "tr-lsp"],
    "python-environments": [
        "python-environments",
        "zh-cn-python-environments",
        "ja-python-environments",
        "ko-python-environments",
        "tr-python-environments",
    ],
    "security": ["security", "zh-cn-security", "ja-security", "ko-security", "tr-security"],
    "development": [
        "development",
        "zh-cn-development",
        "ja-development",
        "ko-development",
        "tr-development",
    ],
    "steward": ["steward", "zh-cn-steward", "ja-steward", "ko-steward", "tr-steward"],
}


def shell_blocks(text):
    return re.findall(r"^```(?:bash|sh)\n(.*?)^```", text, re.MULTILINE | re.DOTALL)


class DocumentIds(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.append(values["id"])


def scoped_element(document, *, element_id=None, class_name=None):
    if element_id is not None:
        pattern = rf'<(section|article|figure|div)\b[^>]*\bid="{re.escape(element_id)}"[^>]*>.*?</\1>'
    else:
        pattern = rf'<section\b[^>]*\bclass="[^"]*\b{re.escape(class_name)}\b[^"]*"[^>]*>.*?</section>'
    match = re.search(pattern, document, re.DOTALL)
    return match.group(0) if match else None


def visible_text(fragment):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def generated_home(lang):
    return (ROOT / "public" / HOME_ROUTES[lang]).read_text(encoding="utf-8")


class InstallationDocumentationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.temp = Path(self.directory.name)
        self.record = self.temp / "calls.jsonl"
        for name in ("npx", "dsh"):
            stub = self.temp / name
            stub.write_text(
                "#!" + sys.executable + "\n"
                "import json, os, pathlib, sys\n"
                "with pathlib.Path(os.environ['DOC_TEST_RECORD']).open('a', encoding='utf-8') as f:\n"
                "    f.write(json.dumps({'tool': pathlib.Path(sys.argv[0]).name, 'args': sys.argv[1:]}) + '\\n')\n",
                encoding="utf-8",
            )
            stub.chmod(0o755)
        self.env = dict(os.environ)
        self.env["PATH"] = str(self.temp) + os.pathsep + os.environ.get("PATH", "")
        self.env["DOC_TEST_RECORD"] = str(self.record)

    def test_install_examples_execute_with_expected_commands(self):
        for page in INSTALL_PAGES:
            with self.subTest(page=page):
                text = (ROOT / "content/topics" / page).read_text(encoding="utf-8")
                blocks = [block for block in shell_blocks(text) if "npx @omagents" in block]
                self.assertEqual(len(blocks), 1, f"{page} must have one executable install block")
                self.record.unlink(missing_ok=True)
                result = subprocess.run(
                    ["sh", "-eu", "-c", blocks[0]],
                    cwd=self.temp,
                    env=self.env,
                    text=True,
                    capture_output=True,
                    timeout=10,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                calls = [
                    json.loads(line)
                    for line in self.record.read_text(encoding="utf-8").splitlines()
                ]
                observed = [(call["tool"], call["args"]) for call in calls]
                self.assertEqual(observed, EXPECTED_COMMANDS)

    def test_core_is_documented_as_an_automatic_dependency(self):
        for page in INSTALL_PAGES:
            with self.subTest(page=page):
                text = (ROOT / "content/topics" / page).read_text(encoding="utf-8")
                self.assertIn("0.31.0", text)
                self.assertNotIn("0.30.0", text)
                self.assertIn("@omagents/core", text)
                self.assertNotRegex(text, r"(?:npx|dsh[^\n]*add)\s+@omagents/core\b")

    def test_every_topic_exists_in_all_five_languages(self):
        topics = ROOT / "content/topics"
        for canonical, variants in TOPIC_PAIRS.items():
            for slug in variants:
                with self.subTest(canonical=canonical, slug=slug):
                    path = topics / f"{slug}.md"
                    self.assertTrue(path.is_file(), f"missing {path}")
                    text = path.read_text(encoding="utf-8")
                    self.assertTrue(text.startswith("+++\n"), slug)
                    frontmatter = text.split("+++", 2)[1]
                    self.assertIn("title = ", frontmatter)
                    self.assertIn("description = ", frontmatter)

    def test_topic_bodies_do_not_start_with_h1_headings(self):
        topics = ROOT / "content/topics"
        for path in sorted(topics.glob("*.md")):
            if path.name in {"_index.md", "zh-cn.md", "ja.md", "ko.md", "tr.md"}:
                continue
            with self.subTest(page=path.name):
                in_fence = False
                headings = []
                for line in path.read_text(encoding="utf-8").splitlines():
                    if line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence and line.startswith("# "):
                        headings.append(line)
                self.assertEqual(headings, [], f"{path.name} has a top-level H1")

    def test_topic_h2_structure_matches_across_languages(self):
        topics = ROOT / "content/topics"
        for canonical, variants in TOPIC_PAIRS.items():
            counts = {}
            for slug in variants:
                text = (topics / f"{slug}.md").read_text(encoding="utf-8")
                body = text.split("+++", 2)[2]
                in_fence = False
                h2_count = 0
                for line in body.splitlines():
                    if line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence and line.startswith("## "):
                        h2_count += 1
                counts[slug] = h2_count
            with self.subTest(canonical=canonical):
                self.assertGreater(counts[canonical], 0, f"{canonical} must have at least one H2")
                self.assertEqual(
                    len(set(counts.values())),
                    1,
                    f"H2 count mismatch across languages for {canonical}: {counts}",
                )

    def test_homepages_have_localized_descriptions_and_unified_ecosystem(self):
        homes = [
            ROOT / "content/_index.md",
            ROOT / "content/zh-cn/_index.md",
            ROOT / "content/ja/_index.md",
            ROOT / "content/ko/_index.md",
            ROOT / "content/tr/_index.md",
        ]
        for home in homes:
            with self.subTest(home=str(home.relative_to(ROOT))):
                text = home.read_text(encoding="utf-8")
                self.assertIn("description = ", text)
                self.assertIn("[extra.ecosystem]", text)
                self.assertIn("[extra.release]", text)
                self.assertEqual(text.count("[[extra.release_cards]]"), 3)
                self.assertNotIn("home-system-map", text)
                self.assertNotIn("[extra.why]", text)
                self.assertNotIn("hero_slides", text)
                self.assertNotIn("kubernetes", text)

    def test_unified_homepage_frontmatter_contract(self):
        reference = data_shape(load_home_frontmatter(HOME_PAGES["en"]))
        for lang, relative_path in HOME_PAGES.items():
            with self.subTest(lang=lang, contract="shape and values"):
                extra = load_home_frontmatter(relative_path)
                locale = HOME_LOCALES[lang]
                prefix = locale["prefix"]
                self.assertEqual(data_shape(extra), reference)
                assert_nonempty_data(self, extra)

                self.assertIn("hero", extra)
                self.assertIn("omagents", extra)
                self.assertIn("steward", extra)
                hero = extra["hero"]
                omagents = extra["omagents"]
                steward = extra["steward"]
                self.assertEqual(hero["primary_url"], f"/topics/{prefix}install/")
                self.assertEqual(hero["secondary_url"], f"/topics/{prefix}steward/")
                self.assertEqual(omagents["status"], locale["available"])
                status = STEWARD_STATUS[lang]
                self.assertEqual(steward["status"], status["status"])
                self.assertEqual(steward["status_note"], status["status_note"])
                self.assertEqual(omagents["version"], "0.31.0")
                self.assertIn(locale["jobs_badge"], omagents["capabilities"])
                self.assertIn(locale["job_board"], omagents["description"])
                self.assertNotIn(locale["overbroad_job_board"], omagents["description"])
                for product in (omagents, steward):
                    self.assertGreaterEqual(len(product["title"]), 34)
                    self.assertGreaterEqual(len(product["description"]), 200)
                    self.assertGreaterEqual(len(re.findall(r"[.!?。！？]", product["description"])), 3)
                self.assertLessEqual(len(steward["description"]), 380)
                for required in PRODUCTION_GATES[lang]:
                    self.assertIn(required, steward["description"])
                for required in INSTALLER_SAFETY[lang]:
                    self.assertIn(required, steward["quickstart_note"])
                self.assertIn("STEWARD_MODE=draft-pr", steward["quickstart_endpoint_note"])
                self.assertIn(PREFLIGHT_REVIEW[lang], steward["quickstart_note"])
                self.assertLessEqual(len(steward["quickstart_note"]), 360)
                self.assertLessEqual(len(steward["quickstart_endpoint_note"]), 260)
                self.assertEqual(omagents["quickstart_command"], EXPECTED_QUICKSTART)
                self.assertTrue(omagents["quickstart_eyebrow"].strip())
                self.assertTrue(omagents["quickstart_kind"].strip())
                self.assertEqual(steward["quickstart_status"], status["quickstart_status"])
                self.assertTrue(omagents["docs_link_text"].strip())
                self.assertEqual(omagents["docs_link_url"], DOCS_URLS[lang])
                self.assertEqual(steward["badges"], EXPECTED_STEWARD_BADGES[lang])

                for product, prefixes in {
                    "omagents": ["quickstart_link", "install_link", "hosts_link", "releases_link", "repository_link"],
                    "steward": ["quickstart_link", "overview_link", "design_link", "plan_link", "runbooks_link", "repository_link"],
                }.items():
                    for action in prefixes:
                        self.assertTrue(extra[product][f"{action}_text"].strip())
                        self.assertTrue(extra[product][f"{action}_url"].strip())
                self.assertEqual(omagents["install_link_url"], f"/topics/{prefix}install/")
                self.assertEqual(omagents["quickstart_link_url"], f"/topics/{prefix}install/")
                self.assertEqual(omagents["hosts_link_url"], f"/topics/{prefix}hosts/")
                self.assertEqual(steward["overview_link_url"], f"/topics/{prefix}steward/")
                self.assertNotEqual(omagents["install_link_text"], omagents["quickstart_link_text"])

                self.assertEqual(len(extra["capabilities"]), 4)
                self.assertEqual(len(extra["hosts_runtime_cards"]), 4)
                self.assertEqual(len(extra["steward_steps"]), 5)
                self.assertEqual(len(extra["steward_safeguards"]), 4)
                self.assertEqual(len(extra["shared_principles"]), 3)
                self.assertEqual(len(extra["provider_cards"]), 3)
                self.assertEqual(len(extra["documentation_cards"]), 2)
                self.assertEqual(len(extra["release_cards"]), 3)
                self.assertEqual(extra["release_cards"][0]["title"], f'OmAgents {omagents["version"]}')
                self.assertEqual(extra["release_cards"][0]["description"], locale["release"])
                self.assertEqual(steward["providers"], ["GitHub", "Gitea", "GitLab"])
                self.assertEqual(extra["maintenance"]["workflow_label"], status["workflow"])
                self.assertEqual(extra["steward_steps"][0]["title"], locale["authorize"])
                self.assertEqual(extra["steward_steps"][-1]["title"], locale["human"])
                self.assertTrue(hero["tablist_label"].strip())
                self.assertTrue(steward["quickstart_eyebrow"].strip())
                self.assertTrue(steward["quickstart_title"].strip())
                self.assertTrue(steward["quickstart_note"].strip())
                # one-line installer quickstart contract (docker compose; observe by default, env vars only)
                self.assertIn("STEWARD_REPO_TOKEN", steward["quickstart_note"])
                self.assertIn("observe", steward["quickstart_note"])
                self.assertTrue(steward["quickstart_endpoint_note"].strip())
                self.assertEqual(steward["quickstart_command"], EXPECTED_STEWARD_QUICKSTART)
                quickstart_lines = steward["quickstart_command"].splitlines()
                self.assertIn("| STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... bash", steward["quickstart_command"])
                self.assertNotIn("steward db migrate", steward["quickstart_command"])
                installer_line = next(i for i, line in enumerate(quickstart_lines) if "install.sh" in line and "bash" in line)
                doctor_comment = next(i for i, line in enumerate(quickstart_lines) if line.startswith("# then:") and "steward doctor" in line)
                self.assertLess(installer_line, doctor_comment)
                if lang == "ja":
                    self.assertNotIn("PROJECTS", hero["eyebrow"])
                    self.assertNotIn("承認", extra["steward_steps"][0]["title"])
                    self.assertIn("権限", extra["steward_steps"][0]["description"])
                    principle = extra["shared_principles"][2]["description"]
                    self.assertIn("認可されていない", principle)
                    self.assertNotIn("承認されない", principle)
                elif lang == "ko":
                    self.assertNotIn("PROJECTS", hero["eyebrow"])
                    final_description = extra["steward_steps"][-1]["description"]
                    self.assertIn("ready validator 검증을 통과하면", final_description)
                    self.assertNotIn("ready validator가 승인하면", final_description)
                    principle = extra["shared_principles"][2]["description"]
                    self.assertIn("권한이 부여되지 않은", principle)
                    self.assertNotIn("승인되지 않은", principle)
                elif lang == "tr":
                    scoped_text = repr({"capabilities": extra["capabilities"], "principles": extra["shared_principles"]})
                    self.assertNotIn("kapsamlı", scoped_text)
                    self.assertIn("kapsamlandırılmış", scoped_text)

                steward_text = repr({
                    "steward": steward,
                    "steps": extra["steward_steps"],
                    "safeguards": extra["steward_safeguards"],
                    "providers": extra["provider_cards"],
                }).lower()
                for forbidden in ("pip install steward", "npx steward", "$ steward --status", "steward is built on omagents", "@omagents/omagents-pi", status["legacy_design"].lower(), status["legacy_runtime"]):
                    self.assertNotIn(forbidden, steward_text)
                if lang != "en":
                    self.assertNotEqual(hero["title"], load_home_frontmatter(HOME_PAGES["en"])["hero"]["title"])
                    self.assertNotEqual(hero["description"], load_home_frontmatter(HOME_PAGES["en"])["hero"]["description"])

    def test_unified_homepage_generated_structure(self):
        for lang in HOME_ROUTES:
            with self.subTest(lang=lang, contract="generated structure"):
                document = generated_home(lang)
                extra = load_home_frontmatter(HOME_PAGES[lang])
                locale = HOME_LOCALES[lang]
                parser = DocumentIds()
                parser.feed(document)
                self.assertEqual(len(parser.ids), len(set(parser.ids)), "duplicate HTML IDs")
                self.assertEqual(len(re.findall(r"<h1\b", document)), 1)
                self.assertNotIn("data-hero-slider", document)
                self.assertNotIn("hero_slides", document)

                hero = scoped_element(document, class_name="home-hero")
                self.assertIsNotNone(hero)
                self.assertIn("data-product-carousel", hero)
                self.assertNotIn("home-system-map", hero)
                self.assertIn('role="tablist"', hero)
                self.assertIn(f'aria-label="{extra["hero"]["tablist_label"]}"', hero)
                for product in ("omagents", "steward"):
                    self.assertIn(f'id="product-tab-{product}" role="tab"', hero)
                    self.assertIn(f'id="product-panel-{product}" role="tabpanel"', hero)
                    self.assertIn(f'href="#product-panel-{product}"', hero)
                self.assertNotIn('data-carousel-playpause', hero)
                self.assertIn('aria-current="true"', hero)
                panels = re.findall(r'<div\b[^>]*\bclass="[^"]*\bhome-product-slide(?:\s|\")[^"]*"[^>]*>', hero)
                self.assertEqual(len(panels), 2)
                self.assertNotIn("inert", " ".join(panels))
                self.assertNotIn('aria-hidden="true"', " ".join(panels))

                omagents_start = hero.index('id="product-panel-omagents"')
                steward_start = hero.index('id="product-panel-steward"')
                omagents_panel = hero[omagents_start:steward_start]
                steward_panel = hero[steward_start:]
                for command in EXPECTED_QUICKSTART.splitlines():
                    if command and not command.startswith("#"):
                        self.assertIn(command, visible_text(omagents_panel))
                self.assertIn(extra["omagents"]["install_link_url"], omagents_panel)
                self.assertIn(extra["omagents"]["hosts_link_url"], omagents_panel)
                self.assertIn(extra["omagents"]["docs_link_text"], omagents_panel)
                self.assertIn(extra["omagents"]["docs_link_url"], omagents_panel)
                self.assertIn(f'aria-label="{extra["hero"]["tablist_label"]}"', hero)
                self.assertIn("quickstart_kind", extra["omagents"])
                self.assertIn("quickstart_status", extra["steward"])
                self.assertIn(f'{extra["omagents"]["quickstart_eyebrow"]} · {extra["omagents"]["quickstart_kind"]}', visible_text(omagents_panel))
                self.assertIn(f'OMAGENTS v{extra["omagents"]["version"]}', visible_text(omagents_panel))
                self.assertIn(extra["steward"]["quickstart_status"], visible_text(steward_panel))
                for badge in EXPECTED_STEWARD_BADGES[lang]:
                    self.assertIn(f'>{badge}<', steward_panel)
                for line in EXPECTED_STEWARD_QUICKSTART.splitlines():
                    if line.strip() and not line.startswith("#"):
                        self.assertIn(line.strip(), visible_text(steward_panel))
                self.assertIn(extra["steward"]["overview_link_url"], steward_panel)
                self.assertIn(extra["steward"]["design_link_url"], steward_panel)
                self.assertIn(extra["steward"]["quickstart_link_url"], steward_panel)
                self.assertIn(extra["steward"]["quickstart_link_text"], visible_text(steward_panel))
                self.assertIn(extra["steward"]["quickstart_endpoint_note"], visible_text(steward_panel))

                section_ids = ["release", "capabilities", "why", "hosts", "documentation"]
                positions = []
                for section_id in section_ids:
                    position = document.find(f'id="{section_id}"')
                    self.assertGreaterEqual(position, 0, f"missing #{section_id}")
                    positions.append(position)
                self.assertEqual(positions, sorted(positions))
                self.assertLess(document.find('class="home-hero"'), positions[0])
                self.assertEqual(document.count('id="run-with-installers"'), 1)

                omagents = scoped_element(document, element_id="omagents")
                steward = scoped_element(document, element_id="steward")
                self.assertIsNotNone(omagents)
                self.assertIsNotNone(steward)
                self.assertIn(extra["omagents"]["releases_link_url"], omagents)
                self.assertIn(extra["omagents"]["repository_link_url"], omagents)
                self.assertIn(extra["steward"]["plan_link_url"], steward)
                self.assertIn(extra["steward"]["runbooks_link_url"], steward)
                self.assertIn(extra["steward"]["repository_link_url"], steward)
                for required_class in ("home-section-release", "home-section-capabilities", "home-section-why", "home-section-hosts", "home-section-docs", "home-cta-banner-emerald"):
                    self.assertIn(required_class, document)
                loop = re.search(r'<ol\b[^>]*\bclass="[^"]*\bhome-steward-loop\b[^"]*"[^>]*>(.*?)</ol>', steward, re.DOTALL)
                self.assertIsNotNone(loop)
                self.assertIn(STEWARD_STATUS[lang]["workflow"], visible_text(steward))
                steps = re.findall(r"<li\b[^>]*>(.*?)</li>", loop.group(1), re.DOTALL)
                self.assertEqual(len(steps), 5)
                self.assertIn(locale["human"], visible_text(steps[-1]))

                documentation = scoped_element(document, element_id="documentation")
                self.assertIsNotNone(documentation)
                self.assertEqual(documentation.count('class="home-card home-card-doc"'), 2)

    def test_unified_homepage_visual_contract(self):
        scss = (ROOT / "sass/_site.scss").read_text(encoding="utf-8")
        docs_scss = (ROOT / "sass/_docs.scss").read_text(encoding="utf-8")
        css = (ROOT / "public/css/styles.css").read_text(encoding="utf-8")
        copy_style = re.search(r"\.code-copy-button\s*\{(.*?)\n\}", docs_scss, re.DOTALL)
        self.assertIsNotNone(copy_style)
        self.assertNotIn("min-height: 4.4rem", copy_style.group(1))
        self.assertIn("inset: -1rem", copy_style.group(1))
        for selector in (
            ".home-hero-grid",
            ".home-quickstart",
            ".home-badges",
            ".home-section-release",
            ".home-section-capabilities",
            ".home-section-why",
            ".home-section-hosts",
            ".home-cta-banner-emerald",
            ".home-carousel-controls",
            ".home-carousel-dot",
            ".pill-emerald",
        ):
            with self.subTest(selector=selector):
                self.assertIn(selector, scss)
                self.assertIn(selector, css)
        self.assertIn("grid-template-columns: 1.15fr 0.85fr", scss)
        self.assertIn("repeat(2, minmax(0, 1fr))", scss)
        self.assertIn("align-items: stretch", scss)
        self.assertIn("width: 100%", scss)
        self.assertIn("height: 100%", scss)
        self.assertNotIn("minmax(0, 7fr) minmax(0, 5fr)", scss)
        self.assertIn("linear-gradient", scss)
        self.assertIn("@media (max-width: 1023px)", scss)
        self.assertIn("@media (max-width: 767px)", scss)
        for document in (scss, css):
            self.assertIn("@media (prefers-reduced-motion: no-preference)", document)
            self.assertIn("@media (prefers-reduced-motion: reduce)", document)
        self.assertIn("animation: none !important", scss)
        self.assertIn("transition: none !important", scss)
        self.assertIn("opacity: 1 !important", scss)
        self.assertIn("transform: none !important", scss)
        self.assertIn("overflow-x: auto", scss)
        self.assertIn("word-break: keep-all", scss)
        self.assertNotIn(".home-system-map", scss)
        self.assertNotIn(".home-carousel-playpause", scss)
        terminal_style = re.search(r"\.home-product-terminal\s*\{(.*?)\n\}", scss, re.DOTALL)
        self.assertIsNotNone(terminal_style)
        self.assertIn("height: auto", terminal_style.group(1))
        self.assertIn("padding: 1.8rem", terminal_style.group(1))
        self.assertNotIn("height: 100%", terminal_style.group(1))
        version_style = re.search(r"\.home-version\s*\{(.*?)\}", scss, re.DOTALL)
        self.assertIsNotNone(version_style)
        self.assertNotIn("font-size", version_style.group(1))
        self.assertIn(".home-product-terminal .home-quickstart-code pre", scss)
        self.assertIn("line-height: 1.5", scss)
        self.assertIn("@media (min-width: 1024px) {\n  .home-hero-inner {\n    padding-bottom: 4rem;", scss)
        self.assertIn(".home-section-release {\n  background: var(--os-bg);\n\n  @media (min-width: 1024px) {\n    padding-top: 6.4rem;", scss)
        controls = re.search(r"\.home-carousel-controls\s*\{(.*?)\n\}", scss, re.DOTALL)
        self.assertIsNotNone(controls)
        self.assertIn("margin-top: 1.2rem", controls.group(1))
        self.assertNotIn("home-hero-slider.js", scss)
        for lang in HOME_ROUTES:
            with self.subTest(lang=lang, assets="local only"):
                document = generated_home(lang)
                self.assertNotIn("home-hero-slider.js", document)
                for match in re.finditer(r"<(?:script|img)\b[^>]*\bsrc=\"([^\"]+)\"", document):
                    self.assertTrue(match.group(1).startswith(("/", "data:")), match.group(1))
                for match in re.finditer(r"<link\b[^>]*\bhref=\"([^\"]+)\"[^>]*>", document):
                    tag = match.group(0)
                    if 'rel="stylesheet"' in tag:
                        self.assertTrue(match.group(1).startswith("/"), match.group(1))

    def test_documentation_entry_points_are_split(self):
        template = (ROOT / "templates/docs.html").read_text(encoding="utf-8")
        self.assertIn('item.id != "steward"', template)
        english_index = (ROOT / "content/topics/_index.md").read_text(encoding="utf-8")
        self.assertNotIn("Steward", english_index)
        self.assertNotIn("durable background jobs", english_index)

        for lang, prefix_data in HOME_LOCALES.items():
            prefix = prefix_data["prefix"]
            with self.subTest(lang=lang, contract="documentation split"):
                index_route = "topics/index.html" if lang == "en" else f"topics/{lang}/index.html"
                if lang == "zh":
                    index_route = "topics/zh-cn/index.html"
                index_document = (ROOT / "public" / index_route).read_text(encoding="utf-8")
                card_links = re.findall(r'<a class="docs-index-card" href="([^"]+)"', index_document)
                self.assertEqual(len(card_links), 4)
                self.assertNotIn(f"/topics/{prefix}steward/", card_links)

                steward_document = (ROOT / "public" / f"topics/{prefix}steward/index.html").read_text(encoding="utf-8")
                for required in (
                    "docs/specs/2026-12-27-steward-design.md",
                    "docs/plans/2026-12-27-steward-implementation.md",
                    "docs/runbooks/deployment.md",
                    "docs/runbooks/onboarding-repo.md",
                ):
                    self.assertIn(required, steward_document)
                sidebar = re.search(r'<nav class="docs-menu"[^>]*>(.*?)</nav>', steward_document, re.DOTALL)
                self.assertIsNotNone(sidebar)
                self.assertNotIn(f"/topics/{prefix}install/", sidebar.group(1))
                self.assertIn(f"/topics/{prefix}steward/", sidebar.group(1))

    def test_navigation_has_two_product_dropdowns(self):
        nav_text = (ROOT / "_data/nav.yml").read_text(encoding="utf-8")
        self.assertEqual(nav_text.count("implementation_plan:"), 5)
        self.assertEqual(nav_text.count("runbooks:"), 5)
        for lang, prefix_data in HOME_LOCALES.items():
            prefix = prefix_data["prefix"]
            with self.subTest(lang=lang, contract="two product menus"):
                for route in (HOME_ROUTES[lang], f"topics/{prefix}install/index.html"):
                    document = (ROOT / "public" / route).read_text(encoding="utf-8")
                    nav = document.split('<div class="site-nav-links">', 1)[1].split('<div class="site-nav-actions">', 1)[0]
                    self.assertEqual(re.findall(r'<details class="site-nav-dropdown ([^"]+)">', nav), ["site-nav-omagents", "site-nav-steward"])
                    self.assertNotIn("site-nav-projects", nav)
                    omagents = re.search(r'<details class="site-nav-dropdown site-nav-omagents">(.*?)</details>', nav, re.DOTALL).group(1)
                    steward = re.search(r'<details class="site-nav-dropdown site-nav-steward">(.*?)</details>', nav, re.DOTALL).group(1)
                    self.assertIn("site-nav-panel-mega", omagents)
                    self.assertEqual(len(re.findall(r'<p class="site-nav-group-label">', omagents)), 4)
                    omagents_links = re.findall(r'<a\b[^>]*href="([^"]+)"', omagents)
                    steward_links = re.findall(r'<a\b[^>]*href="([^"]+)"', steward)
                    self.assertEqual(len(omagents_links), 15)
                    self.assertEqual(len(steward_links), 5)
                    for required in (
                        DOCS_URLS[lang],
                        f"/topics/{prefix}install/",
                        f"/topics/{prefix}hosts/",
                        f"/topics/{prefix}updating/",
                        f"/topics/{prefix}skills/",
                        f"/topics/{prefix}mcp/",
                        f"/topics/{prefix}parallel-jobs/",
                        f"/topics/{prefix}loop-engineering/",
                        f"/topics/{prefix}deep-research/",
                        f"/topics/{prefix}lsp/",
                        f"/topics/{prefix}python-environments/",
                        f"/topics/{prefix}security/",
                        f"/topics/{prefix}development/",
                        "https://github.com/omagents/omagents/releases",
                        "https://github.com/omagents/omagents",
                    ):
                        self.assertIn(required, omagents_links)
                    self.assertEqual(steward_links, [
                        f"/topics/{prefix}steward/",
                        "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md",
                        "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md",
                        "https://github.com/omagents/steward/tree/main/docs/runbooks",
                        "https://github.com/omagents/steward",
                    ])
                    self.assertIn(STEWARD_STATUS[lang]["status"], steward)

    def test_steward_topics_describe_implemented_released_mvp(self):
        for lang, slug in (("en", "steward"), ("zh", "zh-cn-steward"), ("ja", "ja-steward"), ("ko", "ko-steward"), ("tr", "tr-steward")):
            with self.subTest(lang=lang, contract="Steward topic maturity"):
                text = (ROOT / "content/topics" / f"{slug}.md").read_text(encoding="utf-8").lower()
                status = STEWARD_STATUS[lang]
                self.assertIn(status["status"].lower(), text)
                self.assertIn(status["status_note"].lower(), text)
                self.assertNotIn(status["legacy_design"].lower(), text)
                self.assertNotIn(status["legacy_runtime"], text)
                available_logs, gitea_limit = GITEA_LIMITS[lang]
                self.assertIn(available_logs, text)
                self.assertIn(gitea_limit.lower(), text)

    def test_steward_topics_use_current_delivery_model(self):
        for lang, slug in (("en", "steward"), ("zh", "zh-cn-steward"), ("ja", "ja-steward"), ("ko", "ko-steward"), ("tr", "tr-steward")):
            with self.subTest(lang=lang, contract="current delivery model"):
                text = (ROOT / "content/topics" / f"{slug}.md").read_text(encoding="utf-8").lower()
                self.assertIn("ghcr.io/omagents/steward", text)
                self.assertIn("helm", text)
                self.assertIn("docker compose", text)
                self.assertIn("privileged: true", text)
                self.assertIn("uid/gid 10001", text)
                self.assertIn("--network=none", text)
                self.assertNotIn("seccompprofile: unconfined", text)
                self.assertNotIn("/dev/fuse", text)
                self.assertNotIn("cap_add", text)

    def test_unified_homepage_shell_and_social_contract(self):
        nav_text = (ROOT / "_data/nav.yml").read_text(encoding="utf-8")
        default_template = (ROOT / "templates/default.html").read_text(encoding="utf-8")
        nav_js = (ROOT / "static/assets/js/nav.js").read_text(encoding="utf-8")
        self.assertIn('class="no-js"', default_template)
        self.assertIn("classList.remove('no-js')", nav_js)
        self.assertIn("classList.add('js')", nav_js)
        config = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
        self.assertIn("OmAgents", config["extra"]["site_description"])
        self.assertIn("Steward", config["extra"]["site_description"])
        self.assertIn("implemented", config["extra"]["site_description"].lower())
        self.assertIn("mvp", config["extra"]["site_description"].lower())
        self.assertIn("released", config["extra"]["site_description"].lower())
        self.assertNotIn("design phase", config["extra"]["site_description"].lower().replace("-", " "))
        self.assertNotIn("runtime not implemented", config["extra"]["site_description"].lower())
        self.assertNotIn("durable jobs", config["extra"]["site_description"])
        self.assertNotIn("durable jobs", nav_text)
        self.assertNotIn("home-hero-slider.js", (ROOT / "templates/includes/head.html").read_text(encoding="utf-8"))

        for lang in HOME_ROUTES:
            with self.subTest(lang=lang, contract="shell and social"):
                prefix = HOME_LOCALES[lang]["prefix"]
                home_prefix = "/" if lang == "en" else f"/{lang}/"
                if lang == "zh":
                    home_prefix = "/zh-cn/"
                docs_url = DOCS_URLS[lang]
                self.assertIn("projects:", nav_text)
                self.assertIn("footer_blurb:", nav_text)
                description = load_home_data(HOME_PAGES[lang])["description"]
                self.assertIn("OmAgents", description)
                self.assertIn("Steward", description)
                self.assertIn(STEWARD_STATUS[lang]["status"], description)

                for route in (HOME_ROUTES[lang], f"topics/{prefix}install/index.html"):
                    document = (ROOT / "public" / route).read_text(encoding="utf-8")
                    self.assertIn("site-nav-omagents", document)
                    self.assertIn("site-nav-steward", document)
                    self.assertNotIn("site-nav-projects", document)
                    self.assertIn(f'href="{docs_url}"', document)
                    self.assertIn(f'href="/topics/{prefix}steward/"', document)
                    self.assertIn(STEWARD_STATUS[lang]["status"], document)
                    self.assertIn("https://github.com/omagents/omagents/releases", document)
                    self.assertIn("https://github.com/omagents/omagents", document)
                    self.assertIn("https://github.com/omagents/steward", document)
                    footer = re.search(r"<footer\b[^>]*>(.*?)</footer>", document, re.DOTALL)
                    self.assertIsNotNone(footer)
                    footer_text = visible_text(footer.group(1))
                    self.assertIn("OmAgents", footer_text)
                    self.assertIn("Steward", footer_text)

                document = generated_home(lang)
                self.assertIn('property="og:image" content="https://omagents.github.io/img/omagents-banner.png"', document)
                self.assertIn('property="og:image:type" content="image/png"', document)
                self.assertIn('property="og:image:width" content="1200"', document)
                self.assertIn('property="og:image:height" content="630"', document)
                self.assertIn('name="twitter:card" content="summary_large_image"', document)
                for property_name in ("og:image:alt", "twitter:image:alt"):
                    match = re.search(rf'<meta\b[^>]*(?:property|name)="{re.escape(property_name)}"[^>]*content="([^"]+)"', document)
                    self.assertIsNotNone(match, property_name)
                    alt = unescape(match.group(1))
                    self.assertIn("OmAgents", alt)
                    self.assertIn("Steward", alt)

    def test_product_carousel_javascript_contract(self):
        for relative_path in HOME_PAGES.values():
            text = (ROOT / "content" / relative_path).read_text(encoding="utf-8")
            self.assertNotIn("pause_text", text)
            self.assertNotIn("play_text", text)
        path = ROOT / "static/assets/js/home-product-carousel.js"
        self.assertTrue(path.is_file(), "missing product carousel controller")
        script = path.read_text(encoding="utf-8")
        for required in ("inert", "aria-selected", "aria-current", "ArrowLeft", "ArrowRight", "Home", "End", "setInterval", "clearInterval", "7000", "mouseenter", "mouseleave", "focusin", "focusout", "visibilitychange", "prefers-reduced-motion"):
            self.assertIn(required, script)
        for forbidden in ("innerHTML", "pushState", "replaceState"):
            self.assertNotIn(forbidden, script)
        self.assertIn("home-product-carousel.js", (ROOT / "templates/includes/head.html").read_text(encoding="utf-8"))
        for lang in HOME_ROUTES:
            self.assertIn("home-product-carousel.js", generated_home(lang))

        svg = (ROOT / "static/img/omagents-banner.svg").read_text(encoding="utf-8")
        self.assertIn('width="1200"', svg)
        self.assertIn('height="630"', svg)
        self.assertIn('viewBox="0 0 1200 630"', svg)
        self.assertIn("OmAgents", svg)
        self.assertIn("Steward", svg)
        self.assertIn("Build beyond the prompt.", svg)
        png_path = ROOT / "static/img/omagents-banner.png"
        self.assertTrue(png_path.is_file(), "missing social PNG")
        png = png_path.read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (1200, 630))


if __name__ == "__main__":
    unittest.main()
