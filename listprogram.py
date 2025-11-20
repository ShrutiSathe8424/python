# lis = [100,20,3,40]
# lis1 = [1,2,3,4]
# lis.extend(lis1)
# print(lis)
# print(lis[2])


# lis.append(11)
# lis[1]=22
# print(lis)

# lis.remove(22)
# print("remove", lis)


# tu=(1,2,2,43)
# # print(tu.count(2))

# # print(tu.index(2))

# # dic = {"name":"shital","age":20}
# # # print(dic.setdefault("city","pune"))
# # # print(dic.items())
# # print(dic.values())
# # print(dic.get("name"))
# # dic1 = dic.fromkeys(["status"],"learning")
# # print(dic1)

# # dic.update({"status":"w"})
# # print("hghghggh",dic)
# from abc import ABC,abstractmethod
# class fan(ABC) :
#     @abstractmethod
#     def on_fan():
#         pass
#     @abstractmethod
#     def off_fan():
#         pass

# class atomberg(fan):
#     def on_fan(self):
#         print("fan is on")
#     def off_fan(self):
#         print("fan is off")


# obj = atomberg()
# obj.on_fan()
# obj.off_fan()



# class animal:
#     def generation(self):
#          print("animal")

# class cat(animal):
#     def generation1(self):
#          print("cat")

# class dog(animal):
#      def generation2(self):
#           print("dog")

# obj=cat() 
# obj.generation1()
# obj1=dog()
# obj1.generation2()   



# class parent:
#     def dispaly(self):
#         print("hello")
# class child(parent):
#     def dispaly(self):
#         print("hello i am child")


# c_obj=child()
# # c_obj.dispaly()
# parent.dispaly()



# class parent:
#     def display(self):
#         print("display function of parent")
#     def display(self,name):
#         self.name=name
#         print("hello i am ",self.name)
# p =parent()
# p.display("shital")

# sum=lambda x,y:x+y
# print(sum(3,5))