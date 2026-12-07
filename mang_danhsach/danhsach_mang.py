class MyArray:
    def __init__(self, capacity):
        self._data = [0] * capacity
        self.total_mark = 0

    def size(self):
           if not self._data:
                print("Danh sách rỗng")
                return 0
           return self.total_mark
    
    def insert_first(self, value):
         for i in range(self.total_mark+1,0,-1):
              self._data[i] = self._data[i-1]
         self._data[0] = value
         self.total_mark += 1

    def insert_last(self, value):
         if self.total_mark > len(self._data):
              print("Danh sách đã đầy")
         else:
              self._data[self.total_mark] = value
              self.total_mark += 1

    def view_score(self):
         if not self._data or self.total_mark==0:
             print("Danh sách rỗng")
         else:
            print("Danh sách điểm: ")
            for i in range(0, self.total_mark):
                print(self._data[i]," ", end="")
            print()

    # def pop(self):
    #      if not self._data or self.total_mark==0:
    #           print("Danh sách rỗng")
    #      else:
    #         temp = self._data[self.total_mark-1]
    #         self.total_mark += -1
    #         return temp

    def pop(self, index):
         if not self._data or self.total_mark==0:
              print("Danh sách rỗng")
         else:
              if index < 0 or index >= self.total_mark:
                   print(f"{index} nằm ngoài chỉ số mảng")
              else:
                if index == 0: #xóa đầu
                    for i in range (0, self.total_mark-1):
                            self._data[i] = self._data[i+1]
                    self.total_mark += -1
                else: #Xóa ở giữa (kể cả trường hợp xóa đuôi)
                    for i in range (index, self.total_mark-1):
                         self._data[index] = self._data[index+1]
                    self.total_mark += -1    

# Test method:
list_scores_cntt = MyArray(50)

#Test thêm vào đầu
list_scores_cntt.insert_first(7)
list_scores_cntt.insert_first(5)
list_scores_cntt.insert_first(8)
list_scores_cntt.insert_first(10)

#Test thêm vào cuối
list_scores_cntt.insert_last(8)
list_scores_cntt.insert_last(9)
list_scores_cntt.insert_last(4)
# Mong đợi: 10 8 5 7 8 9 4

print("Số điểm trong danh sách: ", list_scores_cntt.size())
print(list_scores_cntt.view_score())
# print("Lấy điểm ở cuối danh sách: ",list_scores_cntt.pop())  # 4
# print("Lấy điểm ở cuối danh sách: ",list_scores_cntt.pop())  # 9

# Danh sách hiện tại: 10 8 5 7 8 9 4
# pop(0) - Bỏ 10
print(list_scores_cntt.pop(0))
print(list_scores_cntt.view_score())

# pop(2) - Bỏ 7
print(list_scores_cntt.pop(2))
print(list_scores_cntt.view_score())