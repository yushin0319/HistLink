"""接続 URL にドライバを明示する engine_url のテスト"""

import pytest
from sqlalchemy import create_engine

from app.database import engine_url


class TestEngineUrl:
    @pytest.mark.parametrize(
        "url",
        [
            "postgresql://u:p@localhost:5432/histlink",
            "postgres://u:p@localhost:5432/histlink",
        ],
    )
    def test_adds_psycopg2_driver(self, url):
        """ドライバ無しの URL は psycopg2 を明示する"""
        assert engine_url(url) == "postgresql+psycopg2://u:p@localhost:5432/histlink"

    @pytest.mark.parametrize(
        "url",
        [
            "postgresql+psycopg2://u:p@localhost:5432/histlink",
            "postgresql+psycopg://u:p@localhost:5432/histlink",
            "sqlite:///./test.db",
        ],
    )
    def test_keeps_explicit_driver_and_other_db(self, url):
        """ドライバ指定済みの URL や別の DB の URL はそのまま返す"""
        assert engine_url(url) == url

    def test_create_engine_uses_psycopg2(self):
        """SQLAlchemy 2.1 は postgresql:// の既定を psycopg (版 3) にしたので、明示しないと import で落ちる"""
        engine = create_engine(engine_url("postgresql://u:p@localhost:5432/histlink"))
        assert engine.dialect.driver == "psycopg2"
