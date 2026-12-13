def sum_scores_by_course(records):
  kq={}
  for course, score in records:
    if course not in kq:
      kq[course]=score
    else:
      kq[course]+=score
      return kq