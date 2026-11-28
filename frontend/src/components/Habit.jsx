import { Check, Pencil, Trash, Save } from 'lucide-react';
import { useState } from 'react';

const Habit = () => {
    const habitItem = [
        {id: 1, habit : "Learn JS", description : "none", isCompleted : false},
        {id: 2, habit : "Learn Python", description : "none", isCompleted : false}
    ]

    

    const [habit, setHabit] = useState(habitItem);
    const [editable, setEditable] = useState(null);
    const saveTask = ()=> setEditable(null);
    const editHabit = (e, id) =>{
        setHabit(items => items.map(item => item.id === id ? {...item, habit: e.target.value} : item))
    }
    const habitArray = habit.map((item)=>{
        return(
            <div key={item.id} className="task-items">
                <div className="task-title">
                    <div>
                        <label className="title">Title: </label>
                        <input type="text"
                        value={item.habit}
                        disabled = {editable !== item.id}
                        onChange={(e)=> editHabit(e, item.id)}></input>
                    </div>
                <div>
                    <Check/>
                </div>
                <div className='icon-group'>
                    {editable !== item.id? <Pencil onClick={()=> setEditable(item.id)}/> :
                    <Save onClick={()=> saveTask()}/>} 
                    
                    <Trash/>
                </div>
                </div>
            </div>
        )
    })
  return (
    <>
        <div className="container">
            <div className="input-box">
                <input type="text"></input>
                <span className="add">Add</span>
            </div>
        </div>
        <div className="task-container">
            {habitArray}

        </div>
    </>
  )
}

export default Habit

