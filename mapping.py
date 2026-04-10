import re

# ============================================================
# 행 정의
# ============================================================
ROWS = [
    (1,  "blank",  "스트라우만 > 임플란트 모형"),
    (2,  "check",  "스트라우만 > 임플란트 모형 > TL"),
    (3,  "check",  "스트라우만 > 임플란트 모형 > BL"),
    (4,  "check",  "스트라우만 > 임플란트 모형 > BLT"),
    (5,  "check",  "스트라우만 > 임플란트 모형 > BLX"),
    (6,  "check",  "스트라우만 > 임플란트 모형 > TLX"),
    (7,  "check",  "스트라우만 > 임플란트 모형 > BLX & BLC"),
    (8,  "blank",  "스트라우만 > 서지컬 키트"),
    (9,  "check",  "스트라우만 > 서지컬 키트 > Full"),
    (10, "check",  "스트라우만 > 서지컬 키트 > BLT"),
    (11, "check",  "스트라우만 > 서지컬 키트 > BLX&TLX"),
    (12, "check",  "스트라우만 > 서지컬 키트 > BLT 가이드키트"),
    (13, "check",  "스트라우만 > 서지컬 키트 > BLX & TLX 가이드키트"),
    (14, "check",  "스트라우만 > 서지컬 키트 > iGUIDE 키트"),
    (15, "blank",  "스트라우만 > 제품브로셔"),
    (16, "check",  "스트라우만 > 제품브로셔 > BLT"),
    (17, "check",  "스트라우만 > 제품브로셔 > TL"),
    (18, "check",  "스트라우만 > 제품브로셔 > BLX"),
    (19, "check",  "스트라우만 > 제품브로셔 > TLX"),
    (20, "check",  "스트라우만 > 제품브로셔 > BLC"),
    (21, "check",  "스트라우만 > 제품브로셔 > Roxolid"),
    (22, "check",  "스트라우만 > 제품브로셔 > SLActive"),
    (23, "blank",  "스트라우만 > 스탠딩 배너"),
    (24, "check",  "스트라우만 > 스탠딩 배너 > 기업"),
    (25, "check",  "스트라우만 > 스탠딩 배너 > SLActive"),
    (26, "check",  "스트라우만 > 스탠딩 배너 > Roxolid"),
    (27, "blank",  "스트라우만 > 기타"),
    (28, "check",  "스트라우만 > 미니배너"),
    (29, "check",  "스트라우만 > 테이블보"),
    (30, "check",  "스트라우만 > 스탠바이미 모니터"),
    (31, "check",  "스트라우만 > 캠퍼스 POP"),
    (32, "check",  "스트라우만 > 카카오플친 POP"),
    (33, "check",  "스트라우만 > x4 더미 TL"),
    (34, "check",  "스트라우만 > x4 더미 BLT"),
    (35, "check",  "스트라우만 > x4 더미 BLX"),
    (36, "check",  "스트라우만 > 방명록"),
    (37, "blank",  "앤서지 > 임플란트 모형"),
    (38, "check",  "앤서지 > 임플란트 모형 > Axiom BL PX/REG"),
    (39, "check",  "앤서지 > 임플란트 모형 > Axiom X3"),
    (40, "check",  "앤서지 > 임플란트 모형 > Axiom X3 메가모델"),
    (41, "blank",  "앤서지 > 서지컬 키트"),
    (42, "check",  "앤서지 > 서지컬 키트 > Axiom Surgical Kit"),
    (43, "check",  "앤서지 > 서지컬 키트 > Integral Guide Kit"),
    (44, "blank",  "앤서지 > 제품브로셔"),
    (45, "check",  "앤서지 > 제품브로셔 > Axiom 제품브로셔"),
    (46, "check",  "앤서지 > 제품브로셔 > Axiom PX파노라마"),
    (47, "check",  "앤서지 > 제품브로셔 > Axiom X3파노라마"),
    (48, "check",  "앤서지 > 제품브로셔 > integral 파노라마"),
    (49, "check",  "앤서지 > 제품브로셔 > 회사 소개서"),
    (50, "blank",  "앤서지 > 기타"),
    (51, "check",  "앤서지 > 기타 > 테이블배너"),
    (52, "blank",  "바이오머테리얼 > 데모제품"),
    (53, "check",  "바이오머테리얼 > 데모제품 > 세라본"),
    (54, "check",  "바이오머테리얼 > 데모제품 > 제이슨 멤브레인"),
    (55, "check",  "바이오머테리얼 > 데모제품 > 엠도게인"),
    (56, "blank",  "바이오머테리얼 > 데모제품 > 수화 및 핸들링 테스트"),
    (57, "check",  "바이오머테리얼 > 데모제품 > 러버블/ 스푼/ 스포이드"),
    (58, "check",  "바이오머테리얼 > 데모제품 > 치아 모델"),
    (59, "blank",  "바이오머테리얼 > 제품브로셔"),
    (60, "check",  "바이오머테리얼 > 제품브로셔 > 세라본"),
    (61, "check",  "바이오머테리얼 > 제품브로셔 > 제이슨 멤브레인"),
    (62, "check",  "바이오머테리얼 > 제품브로셔 > 엠도게인"),
    # 행 63, 64: 정의에 없으므로 blank 처리 (필요 시 수정)
    (63, "blank",  ""),
    (64, "blank",  ""),
]

# ============================================================
# 표기 정규화 함수
# ============================================================
def normalize(text: str) -> str:
    """원문 텍스트를 정규화한다."""
    replacements = [
        ("제품 브로셔",         "제품브로셔"),
        ("BLX & TLX",          "BLX&TLX"),
        ("BLX&TLX",            "BLX&TLX"),          # 이미 정규화된 형태 유지
        ("BLC & BLX",          "BLX & BLC"),
        ("BLX & BLC",          "BLX & BLC"),
        ("Axiom PX 파노라마",   "Axiom PX파노라마"),
        ("Axiom X3 파노라마",   "Axiom X3파노라마"),
        ("Integral 파노라마",   "integral 파노라마"),
        ("러버블/스푼/스포이드","러버블/ 스푼/ 스포이드"),
    ]
    result = text
    for src, dst in replacements:
        result = result.replace(src, dst)
    return result

# ============================================================
# 항목별 키워드/문맥 매핑
# (row_number -> list of keyword-sets that must ALL appear in text)
# 각 튜플: (필수포함 키워드 리스트, 제외해야 할 키워드 리스트)
# ============================================================

# 항목별 판단 로직을 딕셔너리로 정의
# key: row index(1-based)
# value: callable(normalized_text) -> bool

def make_checker(includes: list, excludes: list = None):
    """
    includes: 모두 포함되어야 하는 문자열 목록
    excludes: 하나라도 포함되면 False 처리할 문자열 목록
    """
    def checker(text: str) -> bool:
        for kw in includes:
            if kw.lower() not in text.lower():
                return False
        if excludes:
            for kw in excludes:
                if kw.lower() in text.lower():
                    return False
        return True
    return checker

# ============================================================
# 각 행 판단 함수 정의
# ============================================================
ROW_CHECKERS = {
    # 스트라우만 > 임플란트 모형
    2:  make_checker(["임플란트 모형", "TL"],   excludes=["BLT", "TLX", "BL ", "BLX", "BLC"]),
    3:  make_checker(["임플란트 모형", "BL"],    excludes=["BLT", "BLX", "TLX", "BLC"]),
    4:  make_checker(["임플란트 모형", "BLT"],   excludes=["가이드키트"]),
    5:  make_checker(["임플란트 모형", "BLX"],   excludes=["TLX", "BLC", "가이드키트"]),
    6:  make_checker(["임플란트 모형", "TLX"],   excludes=["BLX", "가이드키트"]),
    7:  make_checker(["임플란트 모형", "BLX", "BLC"]),

    # 스트라우만 > 서지컬 키트
    9:  make_checker(["서지컬 키트", "Full"]),
    10: make_checker(["서지컬 키트", "BLT"],     excludes=["가이드키트", "BLX", "TLX"]),
    11: make_checker(["서지컬 키트", "BLX&TLX"], excludes=["가이드키트"]),
    12: make_checker(["서지컬 키트", "BLT 가이드키트"]),
    13: make_checker(["서지컬 키트", "BLX & TLX 가이드키트"]),
    14: make_checker(["서지컬 키트", "iGUIDE"]),

    # 스트라우만 > 제품브로셔
    16: make_checker(["제품브로셔", "BLT"],      excludes=["가이드키트"]),
    17: make_checker(["제품브로셔", "TL"],        excludes=["BLT", "TLX"]),
    18: make_checker(["제품브로셔", "BLX"],       excludes=["TLX", "BLC"]),
    19: make_checker(["제품브로셔", "TLX"]),
    20: make_checker(["제품브로셔", "BLC"]),
    21: make_checker(["제품브로셔", "Roxolid"]),
    22: make_checker(["제품브로셔", "SLActive"]),

    # 스트라우만 > 스탠딩 배너
    24: make_checker(["스탠딩 배너", "기업"]),
    25: make_checker(["스탠딩 배너", "SLActive"]),
    26: make_checker(["스탠딩 배너", "Roxolid"]),

    # 스트라우만 > 기타
    28: make_checker(["미니배너"]),
    29: make_checker(["테이블보"]),
    30: make_checker(["스탠바이미"]),
    31: make_checker(["캠퍼스 POP"]),
    32: make_checker(["카카오플친"]),
    33: make_checker(["더미 TL"]),
    34: make_checker(["더미 BLT"]),
    35: make_checker(["더미 BLX"]),
    36: make_checker(["방명록"]),

    # 앤서지 > 임플란트 모형
    38: make_checker(["Axiom BL PX"]),
    39: make_checker(["Axiom X3"],               excludes=["파노라마", "메가모델"]),
    40: make_checker(["Axiom X3 메가모델"]),

    # 앤서지 > 서지컬 키트
    42: make_checker(["Axiom Surgical Kit"]),
    43: make_checker(["Integral Guide Kit"]),

    # 앤서지 > 제품브로셔
    45: make_checker(["Axiom 제품브로셔"]),
    46: make_checker(["Axiom PX파노라마"]),
    47: make_checker(["Axiom X3파노라마"]),
    48: make_checker(["integral 파노라마"]),
    49: make_checker(["회사 소개서"]),

    # 앤서지 > 기타
    51: make_checker(["테이블배너"]),

    # 바이오머테리얼 > 데모제품
    53: make_checker(["세라본"],                 excludes=["제품브로셔"]),
    54: make_checker(["제이슨 멤브레인"],         excludes=["제품브로셔"]),
    55: make_checker(["엠도게인"],               excludes=["제품브로셔"]),
    57: make_checker(["러버블/ 스푼/ 스포이드"]),
    58: make_checker(["치아 모델"]),

    # 바이오머테리얼 > 제품브로셔
    60: make_checker(["제품브로셔", "세라본"]),
    61: make_checker(["제품브로셔", "제이슨 멤브레인"]),
    62: make_checker(["제품브로셔", "엠도게인"]),
}

# ============================================================
# 메인 실행 함수
# ============================================================
BLANK_ROWS = {1, 8, 14, 22, 26, 36, 40, 43, 49, 51, 55, 58}

def run(survey_text: str) -> str:
    """
    survey_text: 설문 원문 (문자열)
    반환값: 64줄의 결과 문자열 (빈칸 또는 1 또는 0)
    """
    # 정규화
    normalized = normalize(survey_text)

    lines = []
    for row_num, row_type, label in ROWS:
        if row_type == "blank" or row_num in BLANK_ROWS:
            lines.append("")
        else:
            checker = ROW_CHECKERS.get(row_num)
            if checker is None:
                lines.append("0")
            else:
                result = checker(normalized)
                lines.append("1" if result else "0")

    # ---- 검증 ----
    assert len(lines) == 64, f"줄 수 오류: {len(lines)}"
    for br in BLANK_ROWS:
        assert lines[br - 1] == "", f"행 {br}이 빈칸이 아님: '{lines[br-1]}'"

    return "\n".join(lines)


# ============================================================
# 실행 예시
# ============================================================
if __name__ == "__main__":
    # 원문을 여기에 붙여넣으세요
    survey_text = input("설문 원문을 입력하세요 (여러 줄은 EOF로 종료):\n")

    output = run(survey_text)
    print("\n===== 출력 결과 =====")
    print(output)
