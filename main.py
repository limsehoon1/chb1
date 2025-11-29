import os
from datetime import datetime, date
from io import BytesIO

import pandas as pd
import streamlit as st
import qrcode

# ---------- 기본 설정 ----------
st.set_page_config(
    page_title="QR 출석부",
    page_icon="📋",
    layout="centered",
)

st.title("📋 QR 출석부 웹앱")
st.write(
    """
입장할 때 한 번, 퇴장할 때 한 번 **QR 코드를 스캔**해서  
출입 시간을 자동으로 기록하는 출석부입니다.
"""
)

DATA_FILE = "attendance_log.csv"  # 출석 로그 저장용 CSV 파일


# ---------- 데이터 로드/저장 ----------
def load_data() -> pd.DataFrame:
    """CSV 파일에서 출석 데이터를 로드 (없거나 깨졌으면 새로 생성)."""
    if os.path.exists(DATA_FILE):
        try:
            df = pd.read_csv(DATA_FILE)
            expected = {"code", "direction", "timestamp"}
            if not expected.issubset(df.columns):
                raise ValueError("잘못된 컬럼 구조")
            return df
        except Exception:
            # 파일이 깨져 있으면 새로 시작
            st.warning("기존 출석 데이터 파일을 읽는 데 문제가 있어 새로 시작합니다.")
