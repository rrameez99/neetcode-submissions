class Solution {
    public boolean isValidSudoku(char[][] board) {
        HashSet<String> seenStrings = new HashSet<>();
        for (int row = 0; row < 9; row++){
            for (int col = 0; col < 9; col++){
                char val = board[row][col];
                if (val == '.'){
                    continue;
                }
                String rowKey = val + "-row-" + row;
                String colKey = val + "-col-" + col;
                String boxKey = val + "-box-" + (row/3) + "-" + (col/3);
                if (!seenStrings.add(rowKey) || !seenStrings.add(colKey) || !seenStrings.add(boxKey)) {
                    return false;
                }
            }
        }
        return true;
    }
}
