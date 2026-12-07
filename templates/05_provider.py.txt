"""같은 페이지 묶음을 설정에서 선택한 하나의 제공사에 보냅니다."""
from adapters import claude, gemini, openai, practice
from evidence import validate_findings

ADAPTERS = {
    "practice": practice.generate,
    "openai": openai.generate,
    "gemini": gemini.generate,
    "claude": claude.generate,
}


def generate(pages, cfg):
    """제공사별 응답을 근거가 확인된 공통 항목 목록으로 돌려줍니다."""
    # 수업 입력 시작
    pass  # 이 줄을 오늘 작성할 코드로 교체합니다.
    # 수업 입력 끝
