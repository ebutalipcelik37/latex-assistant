
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class LaTeXValidationIssue:
    """Tespit edilen bir LaTeX doğrulama sorununu temsil eder."""

    code: str
    message: str
    position: int


class LaTeXValidator:
    """LaTeX çıktısının temel yapısal kontrollerini gerçekleştirir."""

    # LaTeX komutlarını ve kontrol edilecek özel
    # karakterleri tanımlayan düzenli ifade.
    TOKEN_PATTERN = re.compile(
        r"\\(?:[A-Za-z]+|[^\r\n])|[{}%]"
    )

    # begin ve end komutlarından sonra gelen ortam adını yakala.
    # Komut ile ortam adı arasındaki yorumlara da izin ver.
    ENVIRONMENT_PATTERN = re.compile(
        r"(?:\s|%[^\r\n]*(?:\r?\n|$))*\{([^{}\s]+)\}"
    )

    # İçerikleri normal LaTeX sözdizimiyle değerlendirilmemesi
    # gereken özel ortamlar.
    LITERAL_ENVIRONMENTS = {
        "verbatim",
        "verbatim*",
        "Verbatim",
        "lstlisting",
        "minted",
        "comment"
    }

    def validate(self, latex: str) -> list[LaTeXValidationIssue]:
        """Temel yapısal sorunları tespit eder ve döndürür."""

        # Açılan yapıların konumlarını saklayan yığınlar.
        brace_stack = []
        environment_stack = []
        math_stack = []

        issues = []

        # Markdown kod bloğu kontrolü.
        text = latex.strip()

        if text.startswith("```"):
            return [
                LaTeXValidationIssue(
                    "markdown_fence",
                    "LaTeX çıktısı Markdown kod bloğu içeriyor.",
                    len(latex) - len(latex.lstrip())
                )
            ]

        if text and text.splitlines()[-1].strip() == "```":
            return [
                LaTeXValidationIssue(
                    "markdown_fence",
                    "LaTeX çıktısı Markdown kod bloğuyla bitiyor.",
                    latex.rfind("```")
                )
            ]

        # Metni başlangıç konumundan itibaren tara.
        cursor = 0

        while True:

            match = self.TOKEN_PATTERN.search(latex, cursor)

            # Kontrol edilecek başka token bulunamadı.
            if match is None:
                break

            token = match.group()
            position = match.start()
            cursor = match.end()

            # LaTeX yorum satırlarını atla.
            if token == "%":

                newline = latex.find("\n", cursor)

                cursor = (
                    len(latex)
                    if newline == -1
                    else newline + 1
                )

                continue

            # \verb ve \verb* komutlarındaki literal içeriği atla.
            if token == r"\verb":

                if latex[cursor:cursor + 1] == "*":
                    cursor += 1

                delimiter = latex[cursor:cursor + 1]

                if not delimiter or delimiter.isspace():
                    return [
                        LaTeXValidationIssue(
                            "unclosed_verb",
                            "Geçersiz verb sınırlayıcısı.",
                            position
                        )
                    ]

                end = latex.find(delimiter, cursor + 1)

                if (
                    end == -1
                    or "\n" in latex[cursor:end]
                    or "\r" in latex[cursor:end]
                ):
                    return [
                        LaTeXValidationIssue(
                            "unclosed_verb",
                            "verb komutu kapatılmamış.",
                            position
                        )
                    ]

                cursor = end + 1

                continue

            # Süslü parantez kontrolü.
            if token == "{":

                brace_stack.append(position)

            elif token == "}":

                if not brace_stack:
                    return [
                        LaTeXValidationIssue(
                            "unexpected_closing_brace",
                            "Eşleşmeyen kapanış süslü parantezi.",
                            position
                        )
                    ]

                brace_stack.pop()

            # LaTeX ortamlarının eşleşmesini kontrol et.
            elif token in (r"\begin", r"\end"):

                environment_match = (
                    self.ENVIRONMENT_PATTERN.match(latex, cursor)
                )

                if environment_match is None:
                    return [
                        LaTeXValidationIssue(
                            "invalid_environment",
                            "LaTeX ortam adı bulunamadı.",
                            position
                        )
                    ]

                name = environment_match.group(1)
                cursor = environment_match.end()

                if token == r"\begin":

                    # Literal ortamların içeriğini ayrıştırma.
                    if name in self.LITERAL_ENVIRONMENTS:

                        end_pattern = re.compile(
                            r"(?m)^[ \t]*"
                            + re.escape(r"\end{" + name + "}")
                            + r"[ \t]*(?=\r?$)"
                        )

                        end_match = end_pattern.search(
                            latex, cursor
                        )

                        if end_match is None:
                            return [
                                LaTeXValidationIssue(
                                    "unclosed_environment",
                                    f"Kapatılmamış ortam: {name}",
                                    position
                                )
                            ]

                        cursor = end_match.end()

                        continue

                    # Açılan ortamı yığına ekle.
                    environment_stack.append((name, position))

                else:

                    if not environment_stack:
                        return [
                            LaTeXValidationIssue(
                                "unexpected_environment_end",
                                f"Eşleşmeyen kapanış ortamı: {name}",
                                position
                            )
                        ]

                    opened_name, _ = environment_stack.pop()

                    if opened_name != name:
                        return [
                            LaTeXValidationIssue(
                                "environment_mismatch",
                                f"{opened_name} ortamı {name} ile kapatılmış.",
                                position
                            )
                        ]

            # Matematik sınırlayıcılarının açılması.
            elif token in (r"\(", r"\["):

                math_stack.append((token, position))

            # Matematik sınırlayıcılarının kapanması.
            elif token in (r"\)", r"\]"):

                expected = {
                    r"\)": r"\(",
                    r"\]": r"\["
                }

                if not math_stack:
                    return [
                        LaTeXValidationIssue(
                            "unexpected_math_end",
                            "Eşleşmeyen matematik sınırlayıcısı.",
                            position
                        )
                    ]

                opened_token, _ = math_stack.pop()

                if opened_token != expected[token]:
                    return [
                        LaTeXValidationIssue(
                            "math_delimiter_mismatch",
                            "Matematik sınırlayıcıları uyuşmuyor.",
                            position
                        )
                    ]

        # Tarama sonunda yığında kalan açılışları kontrol et.

        if brace_stack:
            issues.append(
                LaTeXValidationIssue(
                    "unclosed_brace",
                    "Kapatılmamış süslü parantez.",
                    brace_stack[-1]
                )
            )

        if environment_stack:

            name, position = environment_stack[-1]

            issues.append(
                LaTeXValidationIssue(
                    "unclosed_environment",
                    f"Kapatılmamış ortam: {name}",
                    position
                )
            )

        if math_stack:

            _, position = math_stack[-1]

            issues.append(
                LaTeXValidationIssue(
                    "unclosed_math",
                    "Kapatılmamış matematik sınırlayıcısı.",
                    position
                )
            )

        return issues
