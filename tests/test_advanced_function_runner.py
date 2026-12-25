import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from advanced_function_runner import (AdvancedRunnerError, CPP, starter, wrap_source, _split_signature, _c_default, _java_default, _python_default)


class AdvancedFunctionRunnerTests(unittest.TestCase):
    def test_all_145_supported_problems_have_typed_cpp_methods_and_drivers(self):
        self.assertEqual(set(CPP), set(range(145)))
        for problem_index, (signature, driver) in CPP.items():
            with self.subTest(problem=problem_index):
                template = starter("cpp", problem_index)
                self.assertIn(signature, template)
                wrapped = wrap_source("cpp", template, problem_index)
                self.assertIn("int main()", wrapped)
                self.assertIn(driver.strip(), wrapped)

    def test_all_generated_drivers_are_valid_cpp(self):
        compiler = shutil.which("g++")
        if not compiler:
            self.skipTest("g++ is not installed")
        for problem_index in CPP:
            with self.subTest(problem=problem_index), tempfile.TemporaryDirectory() as temp:
                source = starter("cpp", problem_index)
                ret, _, _ = _split_signature(CPP[problem_index][0])
                source = source.replace("// TODO: implement this method", "return;" if ret == "void" else "return {};")
                source = wrap_source("cpp", source, problem_index)
                path = Path(temp) / "main.cpp"
                path.write_text(source, encoding="utf-8")
                result = subprocess.run(
                    [compiler, "-std=c++17", "-fsyntax-only", str(path)],
                    capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_problem_specific_signatures(self):
        self.assertIn("vector<string> medianFinder(vector<vector<int>> operations)", starter("cpp", 103))
        self.assertIn("vector<vector<int>> subsets(vector<int> nums)", starter("cpp", 104))
        self.assertIn("vector<vector<int>> combinationSum(vector<int> candidates, int target)", starter("cpp", 105))
        self.assertIn("vector<vector<int>> permute(vector<int> nums)", starter("cpp", 106))
        self.assertIn("vector<vector<int>> subsetsWithDup(vector<int> nums)", starter("cpp", 107))
        self.assertIn("vector<vector<int>> combinationSum2(vector<int> candidates, int target)", starter("cpp", 108))
        self.assertIn("bool exist(vector<vector<char>> board, string word)", starter("cpp", 109))
        self.assertIn("vector<vector<string>> partition(string s)", starter("cpp", 110))
        self.assertIn("vector<string> letterCombinations(string digits)", starter("cpp", 111))
        self.assertIn("vector<vector<string>> solveNQueens(int n)", starter("cpp", 112))
        self.assertIn("vector<string> trie(vector<vector<string>> operations)", starter("cpp", 113))
        self.assertIn("vector<string> wordDictionary(vector<vector<string>> operations)", starter("cpp", 114))
        self.assertIn("vector<string> findWords(vector<vector<char>> board, vector<string> words)", starter("cpp", 115))
        self.assertIn("int numIslands(vector<vector<char>> grid)", starter("cpp", 116))
        self.assertIn("Node* cloneGraph(Node* node)", starter("cpp", 117))
        self.assertIn("int maxAreaOfIsland(vector<vector<int>> grid)", starter("cpp", 118))
        self.assertIn("vector<vector<int>> pacificAtlantic(vector<vector<int>> heights)", starter("cpp", 119))
        self.assertIn("vector<vector<char>> solve(vector<vector<char>> board)", starter("cpp", 120))
        self.assertIn("int orangesRotting(vector<vector<int>> grid)", starter("cpp", 121))
        self.assertIn("bool canFinish(int numCourses, vector<vector<int>> prerequisites)", starter("cpp", 122))
        self.assertIn("vector<int> findOrder(int numCourses, vector<vector<int>> prerequisites)", starter("cpp", 123))
        self.assertIn("int ladderLength(string beginWord, string endWord, vector<string> wordList)", starter("cpp", 124))
        self.assertIn("int networkDelayTime(vector<vector<int>> times, int n, int k)", starter("cpp", 125))
        self.assertIn("int minCostConnectPoints(vector<vector<int>> points)", starter("cpp", 126))
        self.assertIn("int findCheapestPrice(int n, vector<vector<int>> flights, int src, int dst, int k)", starter("cpp", 127))
        self.assertIn("int swimInWater(vector<vector<int>> grid)", starter("cpp", 128))
        self.assertIn("vector<string> findItinerary(vector<vector<string>> tickets)", starter("cpp", 129))
        self.assertIn("int climbStairs(int n)", starter("cpp", 130))
        self.assertIn("int minCostClimbingStairs(vector<int> cost)", starter("cpp", 131))
        self.assertIn("int rob(vector<int> nums)", starter("cpp", 132))
        self.assertIn("int rob(vector<int> nums)", starter("cpp", 133))
        self.assertIn("string longestPalindrome(string s)", starter("cpp", 134))
        self.assertIn("int countSubstrings(string s)", starter("cpp", 135))
        self.assertIn("int numDecodings(string s)", starter("cpp", 136))
        self.assertIn("int coinChange(vector<int> coins, int amount)", starter("cpp", 137))
        self.assertIn("int maxProduct(vector<int> nums)", starter("cpp", 138))
        self.assertIn("bool wordBreak(string s, vector<string> wordDict)", starter("cpp", 139))
        self.assertIn("int lengthOfLIS(vector<int> nums)", starter("cpp", 140))
        self.assertIn("int uniquePaths(int m, int n)", starter("cpp", 141))
        self.assertIn("int longestCommonSubsequence(string text1, string text2)", starter("cpp", 142))
        self.assertIn("int minDistance(string word1, string word2)", starter("cpp", 143))
        self.assertIn("int maxCoins(vector<int> nums)", starter("cpp", 144))
        self.assertIn("bool isPalindrome(string s)", starter("cpp", 0))
        self.assertIn("vector<int> twoSum(vector<int> nums, int target)", starter("cpp", 25))
        self.assertIn("double findMedianSortedArrays", starter("cpp", 38))
        self.assertIn("bool isPalindrome(string s)", starter("cpp", 39))
        self.assertIn("vector<vector<int>> threeSum", starter("cpp", 41))
        self.assertIn("long long trap", starter("cpp", 43))
        self.assertIn("vector<vector<int>> insert(vector<vector<int>> intervals, vector<int> newInterval)", starter("cpp", 57))
        self.assertIn("vector<vector<int>> merge(vector<vector<int>> intervals)", starter("cpp", 58))
        self.assertIn("int eraseOverlapIntervals(vector<vector<int>> intervals)", starter("cpp", 59))
        self.assertIn("int findMinArrowShots(vector<vector<int>> points)", starter("cpp", 60))
        self.assertIn("vector<vector<int>> intervalIntersection", starter("cpp", 61))
        self.assertIn("long long maxSubArray(vector<int> nums)", starter("cpp", 62))
        self.assertIn("ListNode* reverseList(ListNode* head)", starter("cpp", 68))
        self.assertIn("ListNode* mergeTwoLists(ListNode* list1, ListNode* list2)", starter("cpp", 69))
        self.assertIn("bool hasCycle(ListNode* head)", starter("cpp", 70))
        self.assertIn("void reorderList(ListNode* head)", starter("cpp", 71))
        self.assertIn("ListNode* removeNthFromEnd(ListNode* head, int n)", starter("cpp", 72))
        self.assertIn("int singleNumber(vector<int> nums)", starter("cpp", 78))
        self.assertIn("int hammingWeight(unsigned int n)", starter("cpp", 79))
        self.assertIn("vector<int> countBits(int n)", starter("cpp", 80))
        self.assertIn("int getSum(int a, int b)", starter("cpp", 81))
        self.assertIn("TreeNode* invertTree(TreeNode* root)", starter("cpp", 82))
        self.assertIn("int maxDepth(TreeNode* root)", starter("cpp", 83))
        self.assertIn("int diameterOfBinaryTree(TreeNode* root)", starter("cpp", 84))
        self.assertIn("bool isBalanced(TreeNode* root)", starter("cpp", 85))
        self.assertIn("bool isSameTree(TreeNode* p, TreeNode* q)", starter("cpp", 86))
        self.assertIn("bool isSubtree(TreeNode* root, TreeNode* subRoot)", starter("cpp", 87))

    def test_rejects_empty_submission(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "  ", 0)

    def test_rejects_missing_problem_index(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "class Solution {};", None)


    def test_problem_73_to_92_signatures(self):
        expected = {73:"RandomNode* copyRandomList(RandomNode* head)",74:"ListNode* addTwoNumbers(ListNode* l1, ListNode* l2)",75:"vector<int> lruCache(int capacity, vector<vector<int>> operations)",76:"ListNode* mergeKLists(vector<ListNode*> lists)",77:"ListNode* reverseKGroup(ListNode* head, int k)",78:"int singleNumber(vector<int> nums)",79:"int hammingWeight(unsigned int n)",80:"vector<int> countBits(int n)",81:"int getSum(int a, int b)",82:"TreeNode* invertTree(TreeNode* root)",88:"TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q)",89:"vector<vector<int>> levelOrder(TreeNode* root)",90:"vector<int> rightSideView(TreeNode* root)",91:"int goodNodes(TreeNode* root)",92:"bool isValidBST(TreeNode* root)",93:"int kthSmallest(TreeNode* root, int k)",94:"TreeNode* buildTree(vector<int> preorder, vector<int> inorder)",95:"int maxPathSum(TreeNode* root)",96:"vector<string> serializeDeserialize(TreeNode* root)",97:"vector<int> kthLargest(int k, vector<int> nums, vector<int> additions)",98:"int lastStoneWeight(vector<int> stones)",99:"vector<vector<int>> kClosest(vector<vector<int>> points, int k)",100:"int findKthLargest(vector<int> nums, int k)",101:"int leastInterval(vector<string> tasks, int n)",102:"vector<vector<int>> designTwitter(vector<vector<int>> operations)"}
        for index, signature in expected.items(): self.assertIn(signature, starter("cpp", index))


    def test_all_145_problems_have_typed_starters_in_four_languages(self):
        for language in ("c", "cpp", "java", "python"):
            for problem_index in range(145):
                with self.subTest(language=language, problem=problem_index):
                    template = starter(language, problem_index)
                    self.assertTrue(template.strip())
                    if language == "cpp":
                        self.assertIn("class Solution", template)
                    elif language == "java":
                        self.assertIn("class Solution", template)
                        self.assertIn("public ", template)
                    elif language == "python":
                        self.assertIn("class Solution:", template)
                        self.assertIn("def ", template)
                    else:
                        self.assertIn("#include", template)
                        self.assertNotIn("class Solution", template)

    def test_rejects_unknown_language(self):
        with self.assertRaises(AdvancedRunnerError):
            starter("javascript", 0)

    def test_rejects_oversized_submission(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "x" * 64_001, 0)


    def test_all_145_generated_python_adapters_are_syntactically_valid(self):
        for problem_index in range(145):
            with self.subTest(problem=problem_index):
                wrapped = wrap_source("python", starter("python", problem_index), problem_index)
                compile(wrapped, f"problem_{problem_index}.py", "exec")
                self.assertIn("if __name__ == '__main__':", wrapped)

    def test_all_145_generated_c_adapters_compile(self):
        compiler = shutil.which("gcc")
        if not compiler:
            self.skipTest("gcc is not installed")
        for problem_index in range(145):
            with self.subTest(problem=problem_index), tempfile.TemporaryDirectory() as temp:
                wrapped = wrap_source("c", starter("c", problem_index), problem_index)
                path = Path(temp) / "main.c"
                path.write_text(wrapped, encoding="utf-8")
                result = subprocess.run([compiler, "-std=c11", "-fsyntax-only", str(path)],
                                        capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_all_145_generated_java_adapters_compile(self):
        compiler = shutil.which("javac")
        if not compiler:
            self.skipTest("javac is not installed")
        for problem_index in range(145):
            with self.subTest(problem=problem_index), tempfile.TemporaryDirectory() as temp:
                wrapped = wrap_source("java", starter("java", problem_index), problem_index)
                path = Path(temp) / "Main.java"
                path.write_text(wrapped, encoding="utf-8")
                result = subprocess.run([compiler, str(path)], cwd=temp,
                                        capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_all_four_languages_generate_a_driver_for_every_supported_problem(self):
        for language in ("c", "cpp", "java", "python"):
            for problem_index in range(145):
                with self.subTest(language=language, problem=problem_index):
                    wrapped = wrap_source(language, starter(language, problem_index), problem_index)
                    if language == "c":
                        self.assertIn("int main(void)", wrapped)
                    elif language == "cpp":
                        self.assertIn("int main()", wrapped)
                    elif language == "java":
                        self.assertIn("public class Main", wrapped)
                    else:
                        self.assertIn("__main__", wrapped)


    def test_all_580_generated_programs_compile_and_execute_smoke_inputs(self):
        compilers = {
            "c": shutil.which("gcc"),
            "cpp": shutil.which("g++"),
            "java": shutil.which("javac"),
        }
        if not all(compilers.values()):
            self.skipTest("gcc, g++, and javac are required for cross-language execution tests")

        smoke = {
            0:"a\n",1:"a\n",2:"0\n",3:"0\n",4:"2\n",5:"1 1\n",6:"0\n",7:"0\n",
            8:"1\n5\n",9:"a\n",10:"a\na\n",11:"1 0\n5\n",12:"1\n",13:"1 0\n5\n",
            14:"1\n5\n",15:"0\n",16:"1\n",17:"1\n5\n",18:"one\n",19:"1\n5\n",
            20:"()\n",21:"I\n",22:"1 5\n5\n",23:"1\n5\n",24:"1\na\n",
            25:"2 5\n2 3\n",26:"1\n5\n",27:"a\na\n",28:"1\na\n",29:"1 1\n5\n",
            30:"1\n5\n",31:"1\n5\n",32:"1 5\n5\n",33:"1 1 5\n5\n",
            34:"1 1\n1\n",35:"1\n5\n",36:"1 5\n5\n",37:"1\nget k 1\n",38:"1 1\n1\n2\n",
            39:"A man, a plan, a canal: Panama\n", 40:"2 9\n2 7\n",
            41:"3\n-1 0 1\n", 42:"2\n1 1\n", 43:"3\n0 1 0\n", 44:"()[]{}\n",
            45:"7\npush -2\npush 0\npush -3\ngetMin\npop\ntop\ngetMin\n",
            46:"5\n2 1 + 3 *\n", 47:"3\n", 48:"8\n73 74 75 71 69 72 76 73\n",
            49:"3 12\n10 8 0\n2 4 1\n", 50:"6\n2 1 5 6 2 3\n",
            51:"6\n7 1 5 3 6 4\n", 52:"abcabcbb\n", 53:"AABABBA\n1\n",
            54:"ab\neidbaooo\n", 55:"ADOBECODEBANC\nABC\n", 56:"8 3\n1 3 -1 -3 5 3 6 7\n",
            57:"2\n1 3\n6 9\n2 5\n", 58:"4\n1 3\n2 6\n8 10\n15 18\n",
            59:"3\n1 2\n2 3\n1 3\n", 60:"2\n1 2\n2 3\n",
            61:"1 1\n1 5\n2 4\n", 62:"5\n-8 -3 -6 -2 -5\n",
            63:"5\n2 3 1 1 4\n",64:"5\n2 3 1 1 4\n",
            65:"5\n1 2 3 4 5\n3 4 5 1 2\n",66:"9 3\n1 2 3 6 2 3 4 7 8\n",
            67:"ababcbacadefegdehijhklij\n",
            68:"3\n1 2 3\n",69:"2 2\n1 3\n2 4\n",
            70:"3 1\n1 2 3\n",71:"3\n1 2 3\n",72:"3 1\n1 2 3\n",
            73:"3\n7 1\n13 0\n11 2\n",74:"3 3\n2 4 3\n5 6 4\n",
            75:"2 5\nput 1 1\nput 2 2\nget 1\nput 3 3\nget 2\n",
            76:"3\n3 1 4 5\n3 1 3 4\n2 2 6\n",77:"5 2\n1 2 3 4 5\n",
            78:"5\n4 1 2 1 2\n",79:"11\n",80:"5\n",81:"2 3\n",82:"7\n4 2 7 1 3 6 9\n",
            83:"3 9 20 null null 15 7\n",84:"1 2 3\n",85:"3 9 20 null null 15 7\n",86:"1 2 3\n1 2 3\n",87:"3 4 5 1 2\n4 1 2\n",
            88:"6 2 8 0 4 7 9 null null 3 5\n2 8\n",89:"3 9 20 null null 15 7\n",90:"1 2 3 null 5 null 4\n",91:"3 1 4 3 null 1 5\n",92:"2 1 3\n",93:"3 1 4 2\n1\n",94:"3\n3 9 20\n9 3 20\n",95:"-10 9 20 null null 15 7\n",96:"1 2 3 null null 4 5\n",97:"3 4 5 8 2\n3 5 10 9 4\n",98:"6\n2 7 4 1 8 1\n",99:"4\n1 3\n-2 2\n2 -2\n5 8\n2\n",100:"6\n3 2 1 5 6 4\n2\n",101:"A A A B B B\n2\n",102:"6\n1 1 5\n2 1 0\n1 2 6\n3 1 2\n2 1 0\n4 1 2\n",
            103:"5\n1 1\n1 2\n2 0\n1 3\n2 0\n",
            104:"3\n1 2 3\n",
            105:"4\n2 3 6 7\n7\n",
            106:"3\n1 2 3\n",
            107:"3\n1 2 2\n",
            108:"10 1 2 7 6 1 5\n8\n",
            109:"3 4\nABCE\nSFCS\nADEE\nABCCED\n",
            110:"aab\n",
            111:"23\n",
            112:"4\n",
            113:"2\ninsert a\nsearch a\n",
            114:"2\naddWord a\nsearch .\n",
            115:"1 1\na\n1\na\n",
            116:"1 1\n1\n",
            117:"1\n0\n",
            118:"3 4\n0 0 1 0\n1 1 1 0\n0 1 0 0\n",
            119:"3 3\n1 2 2\n3 2 3\n2 4 5\n",
            120:"4 4\nXXXX\nXOOX\nXXOX\nXOXX\n",
            121:"3 3\n2 1 1\n1 1 0\n0 1 1\n",
            122:"2 1\n1 0\n",
            123:"2 1\n1 0\n",124:"hit cog\n6\nhot dot dog lot log cog\n",125:"4 3 2\n2 1 1\n2 3 1\n3 4 1\n",126:"3\n0 0\n2 2\n3 10\n",127:"4 4 0 3 1\n0 1 100\n1 2 100\n2 3 100\n0 3 500\n",
            128:"2\n0 2\n1 3\n",129:"1\nJFK KUL\n",130:"2\n",131:"3\n10 15 20\n",132:"4\n1 2 3 1\n",133:"3\n2 3 2\n",134:"babad\n",135:"abc\n",136:"12\n",137:"3\n1 2 5\n11\n",
            138:"4\n2 3 -2 4\n",139:"leetcode 2\nleet code\n",140:"8\n10 9 2 5 3 7 101 18\n",141:"3 7\n",142:"abcde\nace\n",143:"horse\nros\n",144:"4\n3 1 5 8\n",
        }
        cpp_returns = {
            "bool":"false", "int":"0", "long long":"0", "double":"0.0", "string":'""',
            "vector<int>":"{0,0}", "vector<long long>":"{0,0}", "vector<string>":'{"",""}',
            "vector<vector<int>>":"{{0,0}}", "vector<vector<string>>":'{{""}}', "vector<vector<char>>":"{{'a'}}", "ListNode*":"nullptr", "RandomNode*":"nullptr", "TreeNode*":"nullptr", "Node*":"nullptr", "void":"",
        }
        java_returns = {
            "bool":"return false;", "int":"return 0;", "long long":"return 0L;",
            "double":"return 0.0;", "string":'return "";',
            "vector<int>":"return new int[]{0,0};",
            "vector<long long>":"return Arrays.asList(0L,0L);",
            "vector<string>":"return Arrays.asList(\"\",\"\");",
            "vector<vector<int>>":"return Arrays.asList(Arrays.asList(0,0));",
            "vector<vector<string>>":"return Arrays.asList(Arrays.asList(\"\"));", "vector<vector<char>>":"return new ArrayList<>();",
            "ListNode*":"return null;", "RandomNode*":"return null;", "TreeNode*":"return null;", "Node*":"return null;", "void":"return;",
        }
        python_returns = {
            "bool":"return False", "int":"return 0", "long long":"return 0",
            "double":"return 0.0", "string":'return ""',
            "vector<int>":"return [0,0]", "vector<long long>":"return [0,0]",
            "vector<string>":'return ["",""]', "vector<vector<int>>":"return [[0,0]]",
            "vector<vector<string>>":'return [[""]]' , "vector<vector<char>>":"return []",
            "ListNode*":"return None", "RandomNode*":"return None", "TreeNode*":"return None", "Node*":"return None", "void":"return None",
        }
        c_returns = {
            "bool":"return 0;", "int":"return 0;", "long long":"return 0;", "double":"return 0.0;",
            "string":'return "";',
            "vector<int>":"static int v[]={0,0}; return (IntArray){v,2};",
            "vector<long long>":"static long long v[]={0,0}; return (LongArray){v,2};",
            "vector<string>":'static char *v[]={"",""}; return (StringArray){v,2};',
            "vector<vector<int>>":"static int row[]={0,0}; static IntArray v[]={{row,2}}; return (IntMatrix){v,1};",
            "vector<vector<string>>":'static char *row[]={""}; static StringArray v[]={{row,1}}; return (StringMatrix){v,1};', "vector<vector<char>>":"return (CharMatrix){NULL,0};",
            "ListNode*":"return NULL;", "RandomNode*":"return NULL;", "TreeNode*":"return NULL;", "Node*":"return NULL;", "void":"return;",
        }

        for language in ("c", "cpp", "java", "python"):
            for problem_index in range(145):
                with self.subTest(language=language, problem=problem_index), tempfile.TemporaryDirectory() as temp:
                    ret, _, _ = _split_signature(CPP[problem_index][0])
                    source = starter(language, problem_index)
                    if language == "cpp":
                        source = source.replace("// TODO: implement this method", "return " + cpp_returns[ret] + ";")
                        source = wrap_source(language, source, problem_index)
                        path = Path(temp) / "main.cpp"
                        path.write_text(source, encoding="utf-8")
                        built = subprocess.run([compilers["cpp"], "-std=c++17", str(path), "-o", str(Path(temp)/"app")],
                                               capture_output=True, text=True, timeout=30)
                        command = [str(Path(temp)/"app")]
                    elif language == "c":
                        source = source.replace(_c_default(ret), c_returns[ret], 1)
                        source = wrap_source(language, source, problem_index)
                        path = Path(temp) / "main.c"
                        path.write_text(source, encoding="utf-8")
                        built = subprocess.run([compilers["c"], "-std=c11", str(path), "-o", str(Path(temp)/"app")],
                                               capture_output=True, text=True, timeout=30)
                        command = [str(Path(temp)/"app")]
                    elif language == "java":
                        source = source.replace(_java_default(ret), java_returns[ret], 1)
                        source = wrap_source(language, source, problem_index)
                        path = Path(temp) / "Main.java"
                        path.write_text(source, encoding="utf-8")
                        built = subprocess.run([compilers["java"], str(path)], cwd=temp,
                                               capture_output=True, text=True, timeout=30)
                        command = ["java", "-cp", temp, "Main"]
                    else:
                        source = source.replace(_python_default(ret), python_returns[ret], 1)
                        source = wrap_source(language, source, problem_index)
                        path = Path(temp) / "main.py"
                        path.write_text(source, encoding="utf-8")
                        built = subprocess.CompletedProcess([], 0, "", "")
                        command = [shutil.which("python3") or shutil.which("python"), str(path)]

                    self.assertEqual(built.returncode, 0, built.stderr)
                    ran = subprocess.run(command, input=smoke[problem_index], capture_output=True,
                                         text=True, cwd=temp, timeout=10)
                    self.assertEqual(ran.returncode, 0, ran.stderr)


class AdvancedTestBankTests(unittest.TestCase):
    def test_every_advanced_problem_has_three_existing_practice_cases(self):
        from runner import PRACTICE_TESTS
        self.assertEqual(len(PRACTICE_TESTS), 145)
        for problem_index, cases in enumerate(PRACTICE_TESTS):
            with self.subTest(problem=problem_index):
                self.assertGreaterEqual(len(cases), 3)
                for test_input, expected in cases:
                    self.assertIsInstance(test_input, str)
                    self.assertIsInstance(expected, str)
                    self.assertLessEqual(len(test_input), 16_000)
                    self.assertLessEqual(len(expected), 16_000)

    def test_all_145_advanced_hidden_test_slots_exist(self):
        from runner import ADVANCED_HIDDEN_TESTS
        self.assertEqual(len(ADVANCED_HIDDEN_TESTS), 145)
        self.assertTrue(all(isinstance(cases, list) for cases in ADVANCED_HIDDEN_TESTS))

    def test_adapter_compiler_and_smoke_loops_cover_145(self):
        source = Path(__file__).read_text(encoding="utf-8")
        self.assertIn("range(145)", source)
        self.assertNotIn("range(138)", source)


class RunnerVerdictTests(unittest.TestCase):
    def test_output_comparison_handles_newlines_and_trailing_line_spaces(self):
        from runner import outputs_match
        self.assertTrue(outputs_match("1 2  \r\n3\r\n", "1 2\n3\n"))
        self.assertTrue(outputs_match("", ""))
        self.assertFalse(outputs_match("1  2", "1 2"))
        self.assertFalse(outputs_match("1\n2", "1 2"))

    def test_wrong_output_is_not_accepted(self):
        from runner import Handler
        rows = [{"passed": True}, {"passed": False, "hidden": True}]
        summary = Handler.submission_summary(rows)
        self.assertEqual(summary, {"verdict": "Wrong Answer", "passed": 1, "total": 2})

    def test_runtime_and_timeout_verdicts_are_distinct(self):
        from runner import Handler
        runtime = Handler.submission_summary([{"passed": False, "runtime_error": True}])
        timeout = Handler.submission_summary([{"passed": False, "error": "Time limit exceeded (2 seconds)."}])
        self.assertEqual(runtime["verdict"], "Runtime Error")
        self.assertEqual(timeout["verdict"], "Time Limit Exceeded")

    def test_private_hidden_case_loader_accepts_empty_and_boundary_payloads(self):
        import json
        from unittest.mock import patch
        from runner import load_advanced_hidden_cases
        data = [[] for _ in range(145)]
        data[0] = [{"input": "", "output": ""}, {"input": "x" * 16_000, "output": "y" * 16_000}]
        with patch.dict("os.environ", {"NQT_ADVANCED_HIDDEN_CASES_JSON": json.dumps(data)}):
            loaded = load_advanced_hidden_cases()
        self.assertEqual(loaded[0], [("", ""), ("x" * 16_000, "y" * 16_000)])

    def test_private_hidden_case_loader_rejects_invalid_shape_and_oversized_cases(self):
        import json
        from unittest.mock import patch
        from runner import load_advanced_hidden_cases
        with patch.dict("os.environ", {"NQT_ADVANCED_HIDDEN_CASES_JSON": "[]"}):
            with self.assertRaises(ValueError):
                load_advanced_hidden_cases()
        data = [[] for _ in range(145)]
        data[144] = [{"input": "x" * 16_001, "output": ""}]
        with patch.dict("os.environ", {"NQT_ADVANCED_HIDDEN_CASES_JSON": json.dumps(data)}):
            with self.assertRaises(ValueError):
                load_advanced_hidden_cases()


if __name__ == "__main__":
    unittest.main()
