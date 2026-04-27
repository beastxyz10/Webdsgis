## 개요 
동신포장사에서 사용을 하는 포장작업의 공정을 관리 하기 위해서 사용
현장에서 web 으로 전체 발주난 오더를 조회 하고 
현재 작업을 하는 박스의 작업 유무를 등록하도록 함

포장공정은 
제함 (밑판, 옆판 제작)
하조 (실제 포장)
으로 이루어 지고
제함장 2곳 (밑판, 옆판 제작장)
하조장 1곳으로 이루어져 있음
각 작업장에서 작업이 완료가 되었으면 
해당작업을 찾아 작업완료를 누르고 그 일짜를 데이타베이스에 입력을 하여
포장 진행상황을 실시간 으로 조회 가능하도록 함

작업을 찾으려면 유니크한키가
main_order_no, box_no 로 검색을 할수가 있음 (main_order_no 은 like 검색사용)
완전히 유니크 하진 않음 리비전이 일어나면 같을수 있는데 그럴땐 file_name 까지 넣으면 완전해짐

## 기능
1. 오더번호 조회
main_order_no, box_no 로 발주난 박스를 검색


2. 작업내역 등록
현장에서 작업한 내역을 등록을 하는 페이지
발주번호 입력받고 like 검색을 해서 나온 결과의 box_no 를 선택할수 있게 한뒤 옆판작업일,밑판작업일,하조완료일을 등록을 할수 있도록 하고
등록은 해당 레코드의 필드를 선택한 날짜로 수정할수 있도록 함 


3. 미작업된 수량 , 금액이 조회가 되도록 함

## 기능
특정단어를 입력을 하면 
테이블에서 기본검색필드에 검색을 해서 특정단어를 like 검색해서 들어가는
레코드의 기본표시필드 내용을 한글표시명으로 그리드 형식으로 표시 
한 페이지에 10개까지 표시 

핸드폰에서 web 으로 볼거라 화면이 작아 최대한 글자가 크게 보이는것이 좋으며
나이든 사람들이 이용을 할거라 최대한 간단하고 단순 명료하게 표시되길 원함

## 실행 방식
web 로 nas 서버에 있는 marida db 의 내용을 조회 하기 위한 프로그램
파이선 으로 작업
5004 포트 사용 


## 데이타베이스
mariddb 를 사용을 하며 
아이디 패스워드가 baeiktae, Dnflskfk1! 데이타베이스는 baeiktae 를 사용
검색해야할 테이블은 
po_all_in_one 테이블


## 기본검색필드
file_name(파일명), sales_doc_no(발주번호)


## 기본표시필드 (필드명(한글표시명))
main_order_no(발주번호상세), bottom_done_date(밑판작업일),side_done_date(옆판작업일), frame_done_date(하조완료일),input_date(요청일),product_info(오더명),description(상품명)




## 테이블 필드명
file_name,파일명  
request_date,포장요청일    
bottom_done_date,밑판완료일          
side_done_date,옆판완료일          
frame_done_date,하조완료일          
input_date,입력일      
settle_date,정산일      
main_order_no,발주번호 _0000 형식            
breaker_spec,차단기 사양          
product_info,제품 정보        
sales_doc_no,판매문서        
domestic_export,내수 구분(domestic/export)        
wood_heat_flag,목재 열처리 여부(1/0)              
box_count,포장 박스 수량            
doc_created_date,작성일      
request_dept,요청 부서        
manager,담당자  
revision,리비젼    
box_no,BOX NO
box_sibang_nu,시방서 NO      
box_item_no,BOX 품목번호        
description,DESCRIPTION(제품 설명)        
product_len_mm,제품길이(mm)        
product_w_mm,제품폭(mm)      
product_h_mm,제품높이(mm)        
product_weight_kg,제품중량(KG)        
product_type,제품 TYPE    
packaging_type,포장 TYPE    
shockwatch_frame,쇼크와치틀          
box_money_no,BOX 금액 번호        
box_money_balju_no,BOX 금액 발주 번호            
box_descripttion,BOX 금액 설명        
net_weight_kg,N.W (kg)
gross_weight_kg,G.W (kg)
box_l_mm,BOX SIZE L (mm)
box_w_mm,BOX SIZE W (mm)
box_h_mm,BOX SIZE H (mm)
labor_cost_total_krw,인건비(합 원)          
submat_cost_total_krw,부자재비(합 원)            
box_wood_cost_krw,Box 목재비(원)        
box_pack_cost_krw,Box 포장비(원)        
pine_outer_beam_qty,외송각재 수량            
pine_outer_board_qty,외송판재 수량            
spruce_beam_qty,미송각재 수량            
spruce_board_qty,미송판재 수량            
ht_pine_outer_beam_qty,열처리외송각재 수량                  
ht_pine_outer_board_qty,열처리외송판재 수량                  
ht_spruce_beam_qty,열처리미송각재 수량                  
ht_spruce_board_qty,열처리미송판재 수량                  
created_at,생성일      
updated_at,변경일      



