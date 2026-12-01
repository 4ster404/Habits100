import { Check, Pencil, Trash, Save } from 'lucide-react';
import { useState, useEffect } from 'react';
import { instance, ENDPOINTS } from './api';
import { toast } from 'react-toastify';

const Habit = () => {
    const habitItem = [
        // {id: 1, habit : "Learn JS", description : "none", isCompleted : false},
        // {id: 2, habit : "Learn Python", description : "none", isCompleted : false}
    ]

    const [habit, setHabit] = useState(habitItem);
    const [editable, setEditable] = useState(null);
    const [inputHabit, setInputHabit] = useState("");
    
    const editHabit = (e, id) =>{
        setHabit(items => items.map(item => item.id === id ? {...item, title: e.target.value} : item))
    }
    const saveTask = async(id)=> {
        const habitFilter = habit.filter(h => h.id === id)[0]
        
        await instance.put(ENDPOINTS.EDIT_HABIT(id), habitFilter)
        .then(()=>{
            toast.success("Habit successfully updated")
            getAllHabits();
            setEditable(null);
        }).catch(err=> console.log(` ${err}`))
    }

    const habitCompleted = async(id)=> {
        const habitFilter = habit.filter(h => h.id === id)[0]
        habitFilter.isCompleted = !habitFilter.isCompleted
        await instance.put(ENDPOINTS.EDIT_HABIT(id), habitFilter)
        .then(()=>{
            toast.success("Habit successfully updated")
            getAllHabits();
            setEditable(null);
        }).catch(err=> console.log(` ${err}`))
    }

    
    //Gets all current users's habits from db
    const getAllHabits = async() =>{
        await instance.get(ENDPOINTS.GET_HABIT())
        .then(res =>{
          console.log("Habits successfully loaded")  
          return setHabit(res.data)}) 
        .catch(error => console.log(error))    
    }

    const addHabit = async() => {
        await instance.post(ENDPOINTS.CREATE_HABIT(), {title: inputHabit, isCompleted: false}) //TODO: Description
        .then(() => {
            toast.success("Habit created successfully")
            getAllHabits()
            setInputHabit("")
        }).catch(err=> console.log(err))
    }

    const deleteHabit = async(id) =>{
        await instance.delete(ENDPOINTS.DELETE_HABIT(id))
        .then(()=>{
            toast.success("Habit deleted successfully")
            getAllHabits()
        }).catch(err => console.log(err))
    }


    //Renders (getAllHabits()) once
    useEffect(() => {getAllHabits();}, [])
    
    const habitArray = habit.map((item)=>{
        return(
            <div key={item.id} className="task-items" style={{backgroundColor: item.isCompleted ? "#98FF98" : "white"}}>
                <div className="task-title">
                    <div>
                        <label className="title">Title: </label>
                        <input type="text"
                        value={item.title}
                        disabled = {editable !== item.id}
                        onChange={(e)=> editHabit(e, item.id)}></input>
                    </div>
                <div>
                    <Check onClick={()=> habitCompleted(item.id)}/>
                </div>
                <div className='icon-group'>
                    {editable !== item.id? <Pencil onClick={()=> setEditable(item.id)}/> :
                    <Save onClick={()=> saveTask(item.id)}/>} 
                    
                    <Trash onClick={()=> deleteHabit(item.id)}/>
                </div>
                </div>
            </div>
        )
    })

    

  return (
    <>
        <div className="container">
            <div className="input-box">
                <input type="text" value={inputHabit} onChange={(e) => setInputHabit(e.target.value)} ></input>
                <span className="add" onClick={addHabit}>Add</span> 
                {/* why is (addHabit) without parenthesis? res: It does not get executed inmediately without paret */}
            </div>
        </div>
        <div className="task-container">
            {habitArray}

        </div>
    </>
  )
}

export default Habit

