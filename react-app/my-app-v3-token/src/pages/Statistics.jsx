import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Typography,
  Paper,
  Grid,
  Card,
  CardContent,
  CircularProgress,
  Alert,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Chip,
} from '@mui/material';
import {
  Timeline,
  People,
  Favorite,
  TrendingUp,
  FlightTakeoff,
  Schedule,
  Event,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useUser } from '../contexts/Context';
import {
  getVacationStats,
  getTotalUsers,
  getTotalLikes,
  getLikesPerDestination,
} from '../api/apiStatistics';

const Statistics = () => {
  const navigate = useNavigate();
  const { isAdmin } = useUser();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  
  const [vacationStats, setVacationStats] = useState(null);
  const [totalUsers, setTotalUsers] = useState(null);
  const [totalLikes, setTotalLikes] = useState(null);
  const [likesPerDestination, setLikesPerDestination] = useState([]);

  useEffect(() => {
    // Check if user is admin
    if (!isAdmin) {
      navigate('/login');
      return;
    }

    // Fetch all statistics
    const fetchStatistics = async () => {
      try {
        setLoading(true);
        const [vacation, users, likes, destinations] = await Promise.all([
          getVacationStats(),
          getTotalUsers(),
          getTotalLikes(),
          getLikesPerDestination(),
        ]);

        setVacationStats(vacation);
        setTotalUsers(users);
        setTotalLikes(likes);
        setLikesPerDestination(destinations);
        setError(null);
      } catch (err) {
        console.error('Error fetching statistics:', err);
        setError(err.message || 'Failed to load statistics');
      } finally {
        setLoading(false);
      }
    };

    fetchStatistics();
  }, [isAdmin, navigate]);

  if (loading) {
    return (
      <Box
        sx={{
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'center',
          minHeight: '80vh',
        }}
      >
        <CircularProgress size={60} />
      </Box>
    );
  }

  if (error) {
    return (
      <Container maxWidth="md" sx={{ mt: 4 }}>
        <Alert severity="error">{error}</Alert>
      </Container>
    );
  }

  return (
    <Box
      sx={{
        minHeight: '100vh',
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        py: 6,
      }}
    >
      <Container maxWidth="xl">
        {/* Header */}
        <Paper
          elevation={4}
          sx={{
            p: 4,
            mb: 4,
            borderRadius: 3,
            background: 'rgba(255,255,255,0.95)',
            textAlign: 'center',
          }}
        >
          <Timeline sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
          <Typography variant="h3" component="h1" gutterBottom sx={{ fontWeight: 700 }}>
            System Statistics Dashboard
          </Typography>
          <Typography variant="h6" color="text.secondary">
            Overview of vacations, users, and engagement metrics
          </Typography>
        </Paper>

        {/* Main Statistics Cards */}
        <Grid container spacing={3} sx={{ mb: 4 }}>
          {/* Total Users Card */}
          <Grid item xs={12} md={4}>
            <Card
              elevation={6}
              sx={{
                background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                color: 'white',
                height: '100%',
              }}
            >
              <CardContent sx={{ textAlign: 'center', p: 4 }}>
                <People sx={{ fontSize: 60, mb: 2 }} />
                <Typography variant="h6" gutterBottom>
                  Total Users
                </Typography>
                <Typography variant="h2" sx={{ fontWeight: 700 }}>
                  {totalUsers?.total_users || 0}
                </Typography>
              </CardContent>
            </Card>
          </Grid>

          {/* Total Likes Card */}
          <Grid item xs={12} md={4}>
            <Card
              elevation={6}
              sx={{
                background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
                color: 'white',
                height: '100%',
              }}
            >
              <CardContent sx={{ textAlign: 'center', p: 4 }}>
                <Favorite sx={{ fontSize: 60, mb: 2 }} />
                <Typography variant="h6" gutterBottom>
                  Total Likes
                </Typography>
                <Typography variant="h2" sx={{ fontWeight: 700 }}>
                  {totalLikes?.total_likes || 0}
                </Typography>
              </CardContent>
            </Card>
          </Grid>

          {/* Total Vacations Card */}
          <Grid item xs={12} md={4}>
            <Card
              elevation={6}
              sx={{
                background: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
                color: 'white',
                height: '100%',
              }}
            >
              <CardContent sx={{ textAlign: 'center', p: 4 }}>
                <FlightTakeoff sx={{ fontSize: 60, mb: 2 }} />
                <Typography variant="h6" gutterBottom>
                  Total Vacations
                </Typography>
                <Typography variant="h2" sx={{ fontWeight: 700 }}>
                  {(vacationStats?.past_vacations || 0) +
                    (vacationStats?.on_going_vacations || 0) +
                    (vacationStats?.future_vacations || 0)}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        </Grid>

        {/* Vacation Timeline Statistics */}
        <Paper elevation={6} sx={{ p: 4, mb: 4, borderRadius: 3 }}>
          <Typography variant="h5" gutterBottom sx={{ fontWeight: 600, mb: 3 }}>
            <TrendingUp sx={{ verticalAlign: 'middle', mr: 1 }} />
            Vacation Timeline Distribution
          </Typography>
          <Grid container spacing={3}>
            <Grid item xs={12} md={4}>
              <Card sx={{ textAlign: 'center', p: 3, background: '#f5f5f5' }}>
                <Event sx={{ fontSize: 40, color: '#9e9e9e', mb: 1 }} />
                <Typography variant="h6" color="text.secondary">
                  Past Vacations
                </Typography>
                <Typography variant="h3" sx={{ fontWeight: 700, color: '#9e9e9e' }}>
                  {vacationStats?.past_vacations || 0}
                </Typography>
              </Card>
            </Grid>
            <Grid item xs={12} md={4}>
              <Card sx={{ textAlign: 'center', p: 3, background: '#e8f5e9' }}>
                <Schedule sx={{ fontSize: 40, color: '#4caf50', mb: 1 }} />
                <Typography variant="h6" color="text.secondary">
                  Ongoing Vacations
                </Typography>
                <Typography variant="h3" sx={{ fontWeight: 700, color: '#4caf50' }}>
                  {vacationStats?.on_going_vacations || 0}
                </Typography>
              </Card>
            </Grid>
            <Grid item xs={12} md={4}>
              <Card sx={{ textAlign: 'center', p: 3, background: '#e3f2fd' }}>
                <FlightTakeoff sx={{ fontSize: 40, color: '#2196f3', mb: 1 }} />
                <Typography variant="h6" color="text.secondary">
                  Future Vacations
                </Typography>
                <Typography variant="h3" sx={{ fontWeight: 700, color: '#2196f3' }}>
                  {vacationStats?.future_vacations || 0}
                </Typography>
              </Card>
            </Grid>
          </Grid>
        </Paper>

        {/* Likes Per Destination Table */}
        <Paper elevation={6} sx={{ p: 4, borderRadius: 3 }}>
          <Typography variant="h5" gutterBottom sx={{ fontWeight: 600, mb: 3 }}>
            <Favorite sx={{ verticalAlign: 'middle', mr: 1, color: '#f5576c' }} />
            Most Popular Destinations
          </Typography>
          {likesPerDestination && likesPerDestination.length > 0 ? (
            <TableContainer>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell sx={{ fontWeight: 700, fontSize: '1rem' }}>Rank</TableCell>
                    <TableCell sx={{ fontWeight: 700, fontSize: '1rem' }}>Destination</TableCell>
                    <TableCell sx={{ fontWeight: 700, fontSize: '1rem' }} align="right">
                      Likes
                    </TableCell>
                    <TableCell sx={{ fontWeight: 700, fontSize: '1rem' }} align="center">
                      Popularity
                    </TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {likesPerDestination.map((destination, index) => (
                    <TableRow
                      key={index}
                      sx={{ '&:hover': { backgroundColor: '#f5f5f5' } }}
                    >
                      <TableCell>
                        <Chip
                          label={`#${index + 1}`}
                          color={index === 0 ? 'primary' : 'default'}
                          size="small"
                        />
                      </TableCell>
                      <TableCell sx={{ fontSize: '1rem', fontWeight: 500 }}>
                        {destination.destination}
                      </TableCell>
                      <TableCell align="right" sx={{ fontSize: '1.1rem', fontWeight: 600 }}>
                        {destination.likes}
                      </TableCell>
                      <TableCell align="center">
                        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                          {[...Array(Math.min(destination.likes, 5))].map((_, i) => (
                            <Favorite key={i} sx={{ color: '#f5576c', fontSize: 20 }} />
                          ))}
                        </Box>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
          ) : (
            <Alert severity="info">No destination data available yet.</Alert>
          )}
        </Paper>
      </Container>
    </Box>
  );
};

export default Statistics;

