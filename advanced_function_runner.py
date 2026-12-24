"""Function-entrypoint adapters for Test Sections -> Advanced Coding.

Submissions implement Solution.solve(input_text) and return the required output.
The generated driver owns stdin/stdout, so users do not write main().
"""
from __future__ import annotations


class AdvancedRunnerError(ValueError):
    pass


def wrap_source(language: str, source: str) -> str:
    if not isinstance(source, str) or not source.strip():
        raise AdvancedRunnerError("Write your Solution.solve function before running tests.")
    if len(source) > 64_000:
        raise AdvancedRunnerError("Code exceeds the 64 KB limit.")

    if language == "cpp":
        driver = r"""

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string input((istreambuf_iterator<char>(cin)), istreambuf_iterator<char>());
    Solution solution;
    cout << solution.solve(input);
    return 0;
}
"""
    elif language == "java":
        driver = r"""

class Main {
    public static void main(String[] args) throws Exception {
        String input = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8);
        System.out.print(new Solution().solve(input));
    }
}
"""
    elif language == "python":
        driver = r"""

if __name__ == "__main__":
    import sys
    print(Solution().solve(sys.stdin.read()), end="")
"""
    elif language == "c":
        driver = r"""

int main(void) {
    char input[65536] = {0};
    char output[65536] = {0};
    size_t length = fread(input, 1, sizeof(input) - 1, stdin);
    input[length] = '\0';
    solve(input, output, sizeof(output));
    fputs(output, stdout);
    return 0;
}
"""
    else:
        raise AdvancedRunnerError("Choose C, C++, Java or Python.")

    return source.rstrip() + "\n" + driver
